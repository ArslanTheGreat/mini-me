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


class Pass68Round11(unittest.TestCase):
    def test_round_11(self):
        self.assertEqual(read("projects/hidden-gems/Server/TravelDoors.luau"), read("projects/hidden-gems-beta/src/server/TravelDoors.luau"))
        self.assertEqual(read("projects/hidden-gems/Client/TravelDoorsClient.luau"), read("projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"))
        text = cap("end-to-end-proof.log")
        self.assertIn("NO_NEW_HUD_FILE=1", text)
        self.assertIn("PROTECTED_UNTOUCHED=1", text)


if __name__ == "__main__":
    unittest.main()
