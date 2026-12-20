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


class Pass68Round10(unittest.TestCase):
    def test_round_10(self):
        text = cap("copy-pairs.log")
        for m in ("PAIR_TravelDoors=SAME", "PAIR_TravelDoorsClient=SAME", "PAIR_AreaLight=BETA_MINE_BLOCK", "PAIR_RusticLook=BETA_MINE_BLOCK", "PAIR_ZoneSoundscape=MAP_ONLY", "PAIR_Wildlife=MAP_ONLY", "PASS68 COPY PAIRS OK"):
            self.assertIn(m, text, "missing " + m)


if __name__ == "__main__":
    unittest.main()
