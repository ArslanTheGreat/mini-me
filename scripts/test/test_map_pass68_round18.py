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


class Pass68Round18(unittest.TestCase):
    def test_round_18(self):
        text = doc()
        self.assertIn("TEST ONLY", text)
        self.assertIn("0 Studio Play frames", text)
        self.assertIn("captures/map-audit-pass68", text)


if __name__ == "__main__":
    unittest.main()
