import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "ats-keyword-gap" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "ats-keyword-gap" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_ats_keyword_gap", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'resume': 'I used SQL and Excel to grow revenue 80 percent.',
 'notes': 'SQL, Excel, 4 years on the ops report.',
 'must_terms': ['SQL', 'Excel'],
 'gaps': []}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("number" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
