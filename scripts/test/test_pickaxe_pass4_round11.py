"""Pass 4 round 11: MineLifeClient validates CorePop and Pickup payloads."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round11Test(unittest.TestCase):
    def test_mine_client_payload_guards(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        pop = code[code.index("local function popFlash(at, rank)"):code.index("local mineRemoteConnections = {}")]
        self.assertIn('if typeof(at) ~= "Vector3" then\n\t\treturn\n\tend', pop)
        self.assertLess(pop.index('typeof(at) ~= "Vector3"'), pop.index("local made = ensureCorePool()"))
        bind = code[code.index("local function bindMineRemotes(folder)"):code.index("bindMineRemotes(remotes)")]
        self.assertIn('if typeof(rank) ~= "Color3" then\n\t\t\t\treturn\n\t\t\tend', bind)
        self.assertLess(bind.index('typeof(rank) ~= "Color3"'), bind.index("showPickupHint(rank)"))


if __name__ == "__main__":
    unittest.main()
