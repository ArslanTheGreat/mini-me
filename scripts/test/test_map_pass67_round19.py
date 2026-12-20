import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round19(unittest.TestCase):
    def test_round_19(self):
        doc = ROOT / "docs" / "MAP-AUDIT-PASS67.md"
        self.assertTrue(doc.exists(), "pass 67 doc missing")
        text = doc.read_text(encoding="utf-8")
        for target in ("Target 1", "Target 2", "Target 3", "Target 4"):
            self.assertIn(target, text)
        self.assertIn("Already correct", text)
        self.assertIn("PASS67 REAL PROOF OK", text)


if __name__ == "__main__":
    unittest.main()
