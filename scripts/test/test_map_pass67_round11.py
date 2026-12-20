import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round11(unittest.TestCase):
    def test_round_11(self):
        self.assertIn('FAILWAIT_ONE_LINE=1', cap("real-proof.log"), "missing FAILWAIT_ONE_LINE=1")
        self.assertIn('FAILWAIT_NEVER_BOTH=1', cap("real-proof.log"), "missing FAILWAIT_NEVER_BOTH=1")


if __name__ == "__main__":
    unittest.main()
