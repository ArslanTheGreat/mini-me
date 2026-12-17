"""Pass 3 round 10: the legacy trail and aura switches stay off with no trail or aura rule."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round10Test(unittest.TestCase):
    def test_trail_and_aura_switches_off(self) -> None:
        juice = (ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeJuice.luau").read_text(encoding="utf-8")
        self.assertIn("\ttrail = false,", juice)
        self.assertIn("\taura = false,", juice)
        self.assertNotIn("\ttrail = true,", juice)
        self.assertNotIn("\taura = true,", juice)
        client = (ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8")
        self.assertNotIn('Juice.on("trail")', client)
        self.assertNotIn('Juice.on("aura")', client)


if __name__ == "__main__":
    unittest.main()
