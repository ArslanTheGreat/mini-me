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


class Pass68Round09(unittest.TestCase):
    def test_round_09(self):
        text = cap("fail-first.log")
        self.assertIn("Ran 20 tests", text)
        self.assertIn("FAILED (failures=20)", text)


if __name__ == "__main__":
    unittest.main()
