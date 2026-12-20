import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round18(unittest.TestCase):
    def test_round_18(self):
        self.assertEqual(read("projects/hidden-gems/Server/TravelDoors.luau"), read("projects/hidden-gems-beta/src/server/TravelDoors.luau"))
        self.assertEqual(read("projects/hidden-gems/Client/TravelDoorsClient.luau"), read("projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"))
        for rel in ("projects/hidden-gems/Client/TravelDoorsClient.luau", "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"):
            self.assertIn("NO_NEW_HUD_FILE=1", cap("real-proof.log"))
            self.assertIn("PROTECTED_UNTOUCHED=1", cap("real-proof.log"))


if __name__ == "__main__":
    unittest.main()
