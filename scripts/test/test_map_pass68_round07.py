import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass68"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def doc():
    p = ROOT / "docs" / "MAP-AUDIT-PASS68.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass68Round07(unittest.TestCase):
    def test_round_07(self):
        one = cap("map-suite-run1.log")
        two = cap("map-suite-run2.log")
        self.assertIn("Ran 2081 tests", one)
        self.assertIn("Ran 2081 tests", two)
        self.assertIn("OK (skipped=825)", one)
        self.assertIn("OK (skipped=825)", two)
        self.assertIn("PASS68 SUITE TWICE OK", cap("suite-twice-compare.log"))


if __name__ == "__main__":
    unittest.main()
