import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round17(unittest.TestCase):
    def test_round_17(self):
        self.assertIn('PASS67 REAL PROOF OK', cap("real-proof.log"), "missing PASS67 REAL PROOF OK")
        self.assertIn('PASS67 CARD END PROOF OK', cap("real-proof.log"), "missing PASS67 CARD END PROOF OK")
        self.assertIn('PASS67 TWO DOOR ABA PROOF OK', cap("real-proof.log"), "missing PASS67 TWO DOOR ABA PROOF OK")
        self.assertIn('PASS67 FAILED VS WAIT PROOF OK', cap("real-proof.log"), "missing PASS67 FAILED VS WAIT PROOF OK")
        self.assertIn('PASS67 MUTE WAIT PROOF OK', cap("real-proof.log"), "missing PASS67 MUTE WAIT PROOF OK")
        self.assertIn('TEST_ONLY=1', cap("real-proof.log"), "missing TEST_ONLY=1")


if __name__ == "__main__":
    unittest.main()
