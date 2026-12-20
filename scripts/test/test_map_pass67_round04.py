import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round04(unittest.TestCase):
    def test_round_04(self):
        self.assertIn('CARD_CLOSE_LINE_NIL=1', cap("real-proof.log"), "missing CARD_CLOSE_LINE_NIL=1")
        self.assertIn('NEXT_PRESS_WORKS=1', cap("real-proof.log"), "missing NEXT_PRESS_WORKS=1")
        self.assertIn('NEXT_PRESS_LINE_CORRECT=1', cap("real-proof.log"), "missing NEXT_PRESS_LINE_CORRECT=1")


if __name__ == "__main__":
    unittest.main()
