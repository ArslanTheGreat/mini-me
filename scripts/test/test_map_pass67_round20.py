import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round20(unittest.TestCase):
    def test_round_20(self):
        doc = ROOT / "docs" / "MAP-AUDIT-PASS67.md"
        self.assertTrue(doc.exists(), "pass 67 doc missing")
        text = doc.read_text(encoding="utf-8")
        for needle in ("TEST ONLY", "0 Studio Play frames", "PASS67 REAL PROOF OK", "captures/map-audit-pass67"):
            self.assertIn(needle, text)
        self.assertIn("PASS67 REAL PROOF OK", cap("real-proof.log"))


if __name__ == "__main__":
    unittest.main()
