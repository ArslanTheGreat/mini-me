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


class Pass68Round19(unittest.TestCase):
    def test_round_19(self):
        ledger = read("docs/PROOF-LEDGER.md")
        self.assertEqual(ledger.count("| map pass 68 |"), 20)
        self.assertIn("map pass 68 | 20 |", ledger)


if __name__ == "__main__":
    unittest.main()
