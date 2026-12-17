"""Pass 8 round 13: MineLife broadcasts a landed creature swing to other clients and the client validates the echo."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round13Test(unittest.TestCase):
    def test_creature_swing_broadcast(self) -> None:
        server = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        client = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        listener = server[server.index("swing.OnServerEvent:Connect"):server.index("function buildCreature(kind: string, tierId: string)")]
        self.assertIn("swing:FireClient(other, player.Name, spot, #hits > 0)", listener)
        self.assertNotIn("other clients do not need the arc", listener)
        bind_start = client.index("local function bindMineRemotes(folder)")
        bind = client[bind_start:client.index("if remotes then", bind_start)]
        self.assertIn("local swing = folder:WaitForChild(\"Swing\", 20)", bind)
        self.assertIn("if swing and swing:IsA(\"RemoteEvent\") then", bind)
        self.assertIn("if type(whoName) ~= \"string\" or typeof(spot) ~= \"Vector3\" then", bind)
        self.assertIn("swing.OnClientEvent:Connect", bind)


if __name__ == "__main__":
    unittest.main()
