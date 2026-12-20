import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round14(unittest.TestCase):
    def test_round_14(self):
        self.assertIn('MUTE_WHOLE_WAIT=1', cap("real-proof.log"), "missing MUTE_WHOLE_WAIT=1")
        self.assertIn('MUTE_LINE_FULL_SEQUENCE=1', cap("real-proof.log"), "missing MUTE_LINE_FULL_SEQUENCE=1")


if __name__ == "__main__":
    unittest.main()
