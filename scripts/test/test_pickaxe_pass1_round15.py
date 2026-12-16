"""Pass 1 round 15: pickaxe Reach attribute and client fallback match server REACH 13."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PICK = SRC / "shared" / "Pickaxe.luau"
CLIENT = SRC / "client" / "MineLifeClient.luau"
MINING = SRC / "server" / "PhysicalMining.luau"


class PickaxePass1Round15Test(unittest.TestCase):
    def test_reach_is_thirteen_everywhere(self) -> None:
        pick = PICK.read_text(encoding="utf-8")
        client = CLIENT.read_text(encoding="utf-8")
        mining = MINING.read_text(encoding="utf-8")
        self.assertIn("local REACH = 13", mining)
        self.assertIn('tool:SetAttribute("Reach", 13)', pick)
        self.assertNotIn('tool:SetAttribute("Reach", 10)', pick)
        reach = client[client.index("local function reachNow(): number"):client.index("-- Pass 161: one line per swing")]
        self.assertIn("return 13", reach)
        self.assertNotIn("return 10", reach)


if __name__ == "__main__":
    unittest.main()
