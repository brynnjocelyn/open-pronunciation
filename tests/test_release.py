import itertools
import json
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree

from openpron import DATA, Resolver
from openpron.frontend import align
from openpron.improve import check_changes, improve
from openpron.learn import target
from openpron.model import examples, train


class ReleaseTests(unittest.TestCase):
    def test_labels_and_splits(self):
        r = Resolver()
        keys = {(w, s) for w, v in r.lexicon.items() for s in v}
        seen_text = set()
        ids = set()
        for split in ("train", "dev", "test"):
            rows = list(examples(f"corpus/{split}.jsonl"))
            self.assertEqual({(x["word"], x["sense"]) for x in rows}, keys)
            current = {x["text"] for x in rows}
            self.assertFalse(current & seen_text)
            seen_text.update(current)
            pairs = defaultdict(set)
            for x in rows:
                self.assertNotIn(x["id"], ids)
                ids.add(x["id"])
                self.assertIsNotNone(target(r, x))
                if x["category"] == "context":
                    self.assertTrue(x.get("previous") or x.get("following"))
                    pairs[x["text"]].add(x["sense"])
            self.assertTrue(pairs)
            self.assertTrue(all(len(senses) == 2 for senses in pairs.values()))

    def test_portable_training(self):
        retrained = train(examples("corpus/train.jsonl"))
        weights = json.loads(Path("models/context.json").read_text(encoding="utf-8"))
        self.assertEqual(retrained, weights)

    def test_reproduce_learner(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "rules.tsv"
            args = (
                "corpus/train.jsonl",
                "corpus/dev.jsonl",
                "examples/contrast.jsonl",
                DATA / "rules.tsv",
                path,
            )
            report = improve(
                *args,
                model=json.loads(
                    Path("models/context.json").read_text(encoding="utf-8")
                ),
            )
            self.assertEqual(
                report,
                json.loads(
                    Path("reports/improvement.json").read_text(encoding="utf-8")
                ),
            )
            self.assertEqual(
                path.read_bytes(), Path("models/candidate.tsv").read_bytes()
            )
            self.assertGreater(len(report["changes"]), 0)
            with self.assertRaises(FileExistsError):
                improve(*args)

    def test_reject_regressions(self):
        ok = {"id": "dev", "actual": "base", "expected": "base"}
        for choice in [None, "past"]:
            with self.assertRaises(ValueError):
                check_changes([ok], [dict(ok, actual=choice)])

    def test_dialect_agreement(self):
        us = Resolver()
        uk = Resolver(dialect="en-GB")
        for r in [us, uk]:
            self.assertEqual(
                set(r.espeak), {(w, s) for w, v in r.lexicon.items() for s in v}
            )
        for x in examples("examples/contrast.jsonl"):
            a = target(us, x)
            b = target(uk, x)
            self.assertEqual(a.evidence, b.evidence)
            if a.reading:
                self.assertEqual(a.reading.sense, b.reading.sense)
                self.assertIsNone(b.reading.arpabet)
                self.assertTrue(b.reading.misaki)
        s = "The network router."
        self.assertNotEqual(
            us.render(s, format="misaki"), uk.render(s, format="misaki")
        )
        self.assertIn("[[r'u:t3]]", uk.render(s, format="espeak"))
        doc = ElementTree.fromstring(uk.render(s))
        self.assertEqual(doc.get("{http://www.w3.org/XML/1998/namespace}lang"), "en-GB")
        with self.assertRaises(ValueError):
            list(align(uk, {}, s))
        with self.assertRaises(ValueError):
            us.render("[[test]]", format="espeak")

    def test_regional_features(self):
        for a, b, c in itertools.product(
            ["merged", "distinct"], ["merged", "distinct"], ["ant", "ahnt"]
        ):
            r = Resolver(features={"pin-pen": a, "cot-caught": b, "aunt": c})
            for s, choice in [
                ("pen pin", a),
                ("hem him", a),
                ("tin ten", a),
                ("cot caught", b),
                ("don dawn", b),
                ("stock stalk", b),
            ]:
                first, last = r.resolve(s)
                for field in ["ipa", "arpabet", "misaki"]:
                    self.assertEqual(
                        getattr(first.reading, field) == getattr(last.reading, field),
                        choice == "merged",
                    )
                self.assertEqual(
                    len(set(r.render(s, format="espeak").split())),
                    1 if choice == "merged" else 2,
                )
            self.assertEqual(
                r.resolve("aunt")[0].reading.ipa, "ænt" if c == "ant" else "ɑnt"
            )
            self.assertEqual(r.resolve("They live nearby.")[0].reading.sense, "reside")
        self.assertEqual(Resolver().resolve("pen caught"), [])
        with self.assertRaises(ValueError):
            Resolver(features={"pin-pen": "bad"})
        with self.assertRaises(ValueError):
            Resolver(dialect="en-GB", features={"pin-pen": "merged"})

    def test_accent_changes_one_sense(self):
        r = Resolver(accent="examples/american-variant.tsv")
        a, b = r.resolve("A network router. A plunge router.")
        self.assertEqual(a.reading.ipa, "ˈɹuːtɚ")
        self.assertEqual(b.reading.ipa, "ˈɹaʊtɚ")
        self.assertEqual(a.reading.sense, "network")

    def test_linking_r(self):
        r = Resolver(features={"postvocalic-r": "linking"})
        for tail in ["keys", "user", "one", ", already", "."]:
            self.assertEqual(r.resolve("car " + tail)[0].reading.ipa, "kɑː")
        for tail in ["alarm", "hour", "is", "engine"]:
            d = r.resolve("car " + tail)[0]
            self.assertEqual(d.reading.ipa, "kɑːɹ")
            self.assertTrue(d.reading.arpabet.endswith(" R"))
            self.assertIn("[[k'A:r]]", r.render("car " + tail, format="espeak"))
        self.assertEqual(r.resolve("park it")[0].reading.ipa, "pɑːk")

    def test_blind_pack(self):
        import wave

        from tools.listen import prepare, records, summarize

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            wav = root / "voice.wav"
            with wave.open(str(wav), "wb") as out:
                out.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
                out.writeframes(b"\\0" * 200)
            raw = bytearray(wav.read_bytes())
            raw[4:8] = raw[40:44] = b"\xff" * 4
            wav.write_bytes(raw)
            table = root / "pairs.tsv"
            table.write_text(
                "prompt\treference\tcandidate\ntrial\tvoice.wav\tvoice.wav\n"
            )
            panel = root / "pack"
            prepare(table, panel)
            self.assertFalse((panel / "listener/key.tsv").exists())
            self.assertEqual(summarize([panel]), {})
            trial = records(panel / "key.tsv")[0]
            values = "2\t5" if trial["candidate"] == "b" else "5\t2"
            path = panel / "listener/ratings.tsv"
            path.write_text(
                path.read_text().splitlines()[0]
                + "\n"
                + trial["trial"]
                + "\t"
                + values
                + "\t4\t4\n"
            )
            self.assertEqual(summarize([panel])["natural"]["mean_paired_difference"], 3)
            with self.assertRaises(ValueError):
                summarize([panel, panel])
