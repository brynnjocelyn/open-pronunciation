import io
import json
import tempfile
import unittest
import wave
from contextlib import redirect_stdout
from pathlib import Path
from zipfile import ZipFile

from openpron import Resolver
from openpron.evaluate import evaluate
from openpron.model import examples
from tools.check_recording import check
from tools.recorder import build, studies
from tools.rulebook import main as print_rules


class FieldworkTests(unittest.TestCase):
    def test_recorder_build(self):
        self.assertEqual(len(studies()), 6)
        self.assertEqual(sum(len(d["prompts"]) for d in studies().values()), 80)
        page = build()
        self.assertIn("connect-src 'none'", page)
        self.assertNotIn("STUDIES_PLACEHOLDER", page)
        self.assertIn("The car alarm rang.", page)

    def test_offline_audio_review(self):
        wav = io.BytesIO()
        with wave.open(wav, "wb") as w:
            w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            w.writeframes(bytes(32000))
        take = {"id": "R01", "round": 1, "rate": 16000, "frames": 16000}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.zip"

            def pack(rows):
                with ZipFile(path, "w") as z:
                    z.writestr(
                        "manifest.json",
                        json.dumps({"study": "boston", "version": 1, "takes": rows}),
                    )
                    z.writestr("R01-1.wav", wav.getvalue())

            pack([take])
            report = check(path)
            self.assertEqual(report["remaining"], 23)
            self.assertEqual(report["takes"]["R01-1.wav"]["flags"], ["quiet"])
            for rows in [
                [take, take],
                [dict(take, rate=48000)],
                [dict(take, id="B01")],
                [],
            ]:
                pack(rows)
                with self.assertRaises(ValueError):
                    check(path)

    def test_rule_book_is_current(self):
        result = io.StringIO()
        with redirect_stdout(result):
            print_rules()
        self.assertEqual(
            result.getvalue(), Path("RULEBOOK.md").read_text(encoding="utf-8")
        )

    def test_checked_in_benchmarks(self):
        for name in ("context", "combined"):
            weights = json.loads(
                Path(f"models/{name}.json").read_text(encoding="utf-8")
            )
            expected = json.loads(
                Path(f"reports/{name}.json").read_text(encoding="utf-8")
            )
            report = evaluate(
                Resolver(rules="models/candidate.tsv"),
                examples("corpus/test.jsonl"),
                weights,
            )
            self.assertEqual(report, expected)
