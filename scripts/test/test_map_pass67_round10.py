import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round10(unittest.TestCase):
    def test_round_10(self):
        self.assertIn('FAILWAIT_WAIT_FIRST=1', cap("real-proof.log"), "missing FAILWAIT_WAIT_FIRST=1")
        self.assertIn('FAILWAIT_FAILED_WINS=1', cap("real-proof.log"), "missing FAILWAIT_FAILED_WINS=1")
        self.assertIn('FAILWAIT_WAIT_GONE=1', cap("real-proof.log"), "missing FAILWAIT_WAIT_GONE=1")


if __name__ == "__main__":
    unittest.main()
