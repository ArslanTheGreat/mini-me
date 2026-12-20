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


class Pass68Round12(unittest.TestCase):
    def test_round_12(self):
        text = doc()
        for needle in ("Target 1", "Target 2", "Target 3", "Target 4", "Already correct", "PASS68 END TO END PROOF OK"):
            self.assertIn(needle, text, "doc missing " + needle)


if __name__ == "__main__":
    unittest.main()
