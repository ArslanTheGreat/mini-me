import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round09(unittest.TestCase):
    def test_round_09(self):
        for rel in ("projects/hidden-gems/Server/TravelDoors.luau", "projects/hidden-gems-beta/src/server/TravelDoors.luau"):
            s = read(rel)
            block = s[s.index("local function finish("):]
            block = block[:block.index("local attempt")]
            self.assertIn("cancelWait(player)", block, rel)
            self.assertIn("say(player, Cfg.message)", block, rel)
            self.assertIn('player:SetAttribute("BETA_TravelState", "refused")', block, rel)
        for rel in ("projects/hidden-gems/Client/TravelDoorsClient.luau", "projects/hidden-gems-beta/src/client/TravelDoorsClient.luau"):
            c = read(rel)
            self.assertIn("local function showRefused()", c, rel)
            self.assertIn('string.sub(note, 1, 5) == "Wait "', c, rel)
            self.assertIn("showLine(wording())", c, rel)
        self.assertIn("FAILWAIT_FAILED_WINS=1", cap("real-proof.log"))


if __name__ == "__main__":
    unittest.main()
