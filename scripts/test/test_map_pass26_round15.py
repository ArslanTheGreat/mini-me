"""Map audit pass 26 round 15: HG_DeepGate.send indexes raw player.Character without an Instance guard (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round15(unittest.TestCase):
    def test_deep_gate_player_guard(self) -> None:
        raw = (MAP / "Top" / "HG_DeepGate.luau").read_text(encoding="utf-8")
        send = raw[raw.index("local function send(player, gate)"):raw.index("if holder then")]
        self.assertIn('if typeof(player) ~= "Instance" then', send)
        self.assertIn("local character = player.Character", send)
        self.assertIn('if typeof(character) ~= "Instance" then', send)
        self.assertLess(send.index('if typeof(player) ~= "Instance" then'), send.index("local character"))

if __name__ == "__main__":
    unittest.main()
