import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from openpron import Resolver
from openpron.evaluate import evaluate
from openpron.frontend import align, load_cmu
from openpron.learn import propose, target
from openpron.model import examples, predict, train
from tools.wiki import convert


def case(text, word, sense):
    a = text.lower().index(word)
    return {
        "text": text,
        "start": a,
        "end": a + len(word),
        "word": word,
        "sense": sense,
    }


class Tests(unittest.TestCase):
    def setUp(self):
        self.r = Resolver()

    def test_contrasts(self):
        coverage = set()
        for row in examples("examples/contrast.jsonl"):
            with self.subTest(row=row):
                d = target(self.r, row)
                self.assertIsNotNone(d)
                self.assertEqual(d.reading.sense if d.reading else None, row["sense"])
                if d.reading:
                    coverage.add((d.reading.word, d.reading.sense))
        self.assertEqual(
            coverage, {(w, s) for w, v in self.r.lexicon.items() for s in v}
        )

    def test_all_rules_have_a_winning_example(self):
        from tools.rulebook import rule_examples

        expected = {r.id for rules in self.r.rules.values() for r in rules}
        self.assertEqual(expected, set(rule_examples(self.r)))

    def test_questions_and_repeated_targets(self):
        text = "Did he read the page she read last night?"
        for dialect in ("en-US", "en-GB"):
            resolver = Resolver(dialect=dialect)
            self.assertEqual(
                [d.reading.sense for d in resolver.resolve(text)], ["base", "past"]
            )
            self.assertEqual(
                resolver.resolve("Has she read it?")[0].reading.sense, "past"
            )
            self.assertEqual(
                resolver.resolve("They now live in town.")[0].reading.sense, "reside"
            )

    def test_exact_offsets(self):
        t = "🎶 Café!\n  They live here. The show is LIVE."
        ds = self.r.resolve(t)
        self.assertEqual([d.reading.ipa for d in ds], ["lɪv", "laɪv"])
        self.assertEqual([t[d.start : d.end] for d in ds], ["live", "LIVE"])

    def test_context_boundaries(self):
        self.assertIsNone(
            self.r.resolve("We went fishing. It was fun. I saw the bass.")[0].reading
        )
        self.assertEqual(
            self.r.resolve("I saw the bass. The band was loud.")[0].reading.sense,
            "music",
        )
        self.assertEqual(
            self.r.resolve("Please read it.", previous="It happened yesterday.")[
                0
            ].reading.sense,
            "base",
        )
        self.assertEqual(self.r.resolve("My read‑only folder.")[0].reading.ipa, "ɹiːd")
        self.assertFalse(self.r.resolve("Thread delivery, already live_stream."))

    def test_same_sentence(self):
        text = "I read it yesterday and will read it again."
        self.assertEqual(
            [d.reading.sense for d in self.r.resolve(text)], ["past", "base"]
        )
        self.assertEqual(
            self.r.render("We live here.", format="misaki"), "We [live](/lˈɪv/) here."
        )

    def test_unknown(self):
        self.assertEqual(self.r.resolve("I read it.")[0].reason, "unknown")
        self.assertEqual(self.r.render("I read it.", format="misaki"), "I read it.")
        with self.assertRaises(ValueError):
            self.r.render("[live](/x/)", format="misaki")

    def test_xml(self):
        t = "A & B < C. We live here."
        doc = ElementTree.fromstring(self.r.render(t))
        self.assertEqual("".join(doc.itertext()), t)
        self.assertEqual(doc[0].attrib["ph"], "lɪv")

    def test_cmu(self):
        with TemporaryDirectory() as d:
            path = Path(d) / "cmu"
            path.write_text("we W IY1 # comment\nwe(2) W IY0\nread R EH1 D\n")
            cmu = load_cmu(path)
            self.assertEqual(cmu["we"], ["W IY1", "W IY0"])
            rows = list(align(self.r, cmu, "We read xyzq."))
            self.assertEqual(
                [r["source"] for r in rows],
                ["cmudict", "unknown", "oov", "punctuation"],
            )
            self.assertIsNone(rows[1]["arpabet"])

    def test_external_byte_offsets(self):
        r = convert(
            {
                "sentence": "🎵 read",
                "homograph": "read",
                "wordid": "read_past",
                "start": "5",
                "end": "9",
            }
        )
        self.assertEqual(r, case("🎵 read", "read", "past"))

    def test_invalid_rules(self):
        with TemporaryDirectory() as d:
            p = Path(d) / "rules.tsv"
            for line in [
                "read.wrong.bad\tleft\tthey",
                "read.base.bad\tframe\tthey",
                "live.active.bad\tunsafe\tfoo",
            ]:
                p.write_text("id\tscope\tcues\n" + line + "\n")
                with self.assertRaises(ValueError):
                    Resolver(rules=p)

    def test_model_fallback_and_conflict(self):
        rows = [
            case("I read it.", "read", s) | {"previous": prev}
            for s, prev in [("base", "Routine."), ("past", "Finished.")]
        ]
        model = train(rows)
        self.assertEqual(model, train(rows))
        r = Resolver(model=json.loads(json.dumps(model)))
        for row in rows:
            d = target(r, row)
            self.assertEqual(d.reason, "model")
            self.assertEqual(d.reading.sense, row["sense"])
        self.assertIsNone(predict(model, "xyz", 0, 3))
        conflict = case("I read it.", "read", None) | {
            "previous": "Yesterday.",
            "following": "Every morning.",
        }
        self.assertEqual(target(r, conflict).reason, "conflict")
        metrics = evaluate(self.r, rows + [conflict], model)["all"]["combined"]
        self.assertEqual(metrics["correct"], 2)
        self.assertEqual(metrics["ambiguous_withheld"], 1)

    def test_rule_learning(self):
        rows = [
            case(f"Station {i} offers live sports.", "live", "active") for i in range(6)
        ]
        additions = list(propose(self.r, rows[:4], rows[4:]))
        self.assertEqual(len(additions), 1)
        self.assertIsNone(target(self.r, rows[0]).reading)
        self.assertFalse(
            list(
                propose(self.r, rows[:4], rows[4:], protect=[dict(rows[0], sense=None)])
            )
        )
        self.assertFalse(list(propose(self.r, rows[:4], rows[4:5] * 3)))
        with self.assertRaises(ValueError):
            list(propose(self.r, rows, rows))
