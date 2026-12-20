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


class Pass68Round06(unittest.TestCase):
    def test_round_06(self):
        text = cap("end-to-end-proof.log")
        order = ["STEP_SPAWN=1", "STEP_WALK_TO_DOOR=1", "STEP_TRAVEL_ACCEPTED=1", "STEP_ARRIVE_FIRST=1", "STEP_COME_BACK=1", "STEP_BENCH_INDOOR=1", "STEP_BORDER_ONE_BED_SET=1", "STEP_DEATH_RESPAWN_CLEAN=1"]
        last = -1
        for m in order:
            i = text.find(m)
            self.assertGreater(i, last, "step order wrong at " + m)
            last = i


if __name__ == "__main__":
    unittest.main()
