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


class Pass68Round08(unittest.TestCase):
    def test_round_08(self):
        text = cap("suite-twice-compare.log")
        for m in ("RUN1_RAN=2101", "RUN2_RAN=2101", "RUN1_SKIPPED=825", "RUN2_SKIPPED=825", "SUITE_TWICE_SAME=1", "FLAKY_TEST=none", "PASS68 SUITE TWICE OK"):
            self.assertIn(m, text, "missing " + m)


if __name__ == "__main__":
    unittest.main()
