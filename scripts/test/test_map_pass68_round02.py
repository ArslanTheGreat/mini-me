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


class Pass68Round02(unittest.TestCase):
    def test_round_02(self):
        text = cap("end-to-end-proof.log")
        for m in ("STEP_WALK_TO_DOOR=1", "STEP_TRAVEL_ACCEPTED=1", "STEP_TRAVEL_CUE_ONCE=1", "STEP_ARRIVE_FIRST=1", "STEP_ARRIVAL_CUE_ONCE=1"):
            self.assertIn(m, text, "missing " + m)


if __name__ == "__main__":
    unittest.main()
