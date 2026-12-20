import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round05(unittest.TestCase):
    def test_round_05(self):
        for rel in ("projects/hidden-gems/Server/TravelDoors.luau", "projects/hidden-gems-beta/src/server/TravelDoors.luau"):
            s = read(rel)
            self.assertIn("if waitRun[player] and waitDoor[player] ~= door then", s, rel)
            self.assertIn("waitDoor[player] = door", s, rel)
            self.assertIn('player:SetAttribute("BETA_TravelNoteDoor", door.key)', s, rel)
        self.assertIn("ABA_ONE_TASK=1", cap("real-proof.log"))


if __name__ == "__main__":
    unittest.main()
