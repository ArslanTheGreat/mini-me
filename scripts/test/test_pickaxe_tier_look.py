"""Pickaxe tier look pass: grounded colours and trim per tier (TEST ONLY).

Pins the eight-tier look table in `PickaxeTiers.LOOK` and the `Tools.build` look
application. No Studio Play frame.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
TIERS = BETA / "shared" / "PickaxeTiers.luau"
TOOLS = BETA / "shared" / "Tools.luau"
MAP_TIERS = MAP / "Shared" / "PickaxeTiers.luau"
MAP_TOOLS = MAP / "Shared" / "Tools.luau"

ORDER = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def look_blocks(text: str) -> dict[str, str]:
    start = text.index("PickaxeTiers.LOOK = {")
    end = text.index("\n}\n", start)
    block = text[start:end]
    found = {}
    for key in ORDER:
        match = re.search(rf"\b{key} = \{{(.*?)\n\t\}},", block, re.S)
        if match:
            found[key] = match.group(1)
    return found


def rgb(block: str, field: str) -> tuple[int, int, int]:
    match = re.search(rf"{field} = \{{ (\d+), (\d+), (\d+) \}}", block)
    if not match:
        raise AssertionError(f"missing {field}")
    return tuple(int(v) for v in match.groups())


class PickaxeTierLookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tiers_raw = TIERS.read_text(encoding="utf-8")
        self.tiers = code_only(self.tiers_raw)
        self.tools = code_only(TOOLS.read_text(encoding="utf-8"))
        self.blocks = look_blocks(self.tiers_raw)

    def test_every_tier_has_a_look_row(self) -> None:
        self.assertEqual(ORDER, list(self.blocks))
        for key, block in self.blocks.items():
            for field in ("tint", "trim", "wrap"):
                rgb(block, field)
            for field in ("material", "trimMaterial", "wrapMaterial"):
                self.assertRegex(block, rf'{field} = "[A-Za-z]+"', f"{key}: {field}")
            self.assertRegex(block, r"flat = (true|false)", f"{key}: flat")

    def test_colours_are_grounded_not_neon_gold_or_purple(self) -> None:
        for key, block in self.blocks.items():
            for field in ("tint", "trim", "wrap"):
                r, g, b = rgb(block, field)
                self.assertGreaterEqual(min(r, g, b), 30, f"{key} {field} too dark")
                self.assertLessEqual(max(r, g, b), 200, f"{key} {field} too bright/neon")
                self.assertFalse(r > g + 25 and b > g + 25, f"{key} {field} reads purple")
                self.assertFalse(r > 200 and g > 170 and b < 120, f"{key} {field} reads bright gold")

    def test_each_tier_tint_is_distinct(self) -> None:
        tints = [rgb(block, "tint") for block in self.blocks.values()]
        self.assertEqual(len(ORDER), len(set(tints)), "every tier needs its own tint")
        for a, b in (("wood", "stone"), ("copper", "iron"), ("gold", "crystal"), ("obsidian", "uranium")):
            self.assertNotEqual(rgb(self.blocks[a], "tint"), rgb(self.blocks[b], "tint"),
                                f"{a} and {b} share a borrowed mesh and must differ")

    def test_stone_is_a_clear_grey_head_and_wood_is_warm(self) -> None:
        wood = rgb(self.blocks["wood"], "tint")
        stone = rgb(self.blocks["stone"], "tint")
        self.assertGreater(wood[0], wood[2] + 40, "wood tint should be warm")
        self.assertLessEqual(abs(stone[0] - stone[2]), 12, "stone tint should be neutral grey")
        self.assertGreater(stone[1], stone[2], "stone tint should lean cool grey")

    def test_obsidian_and_uranium_are_flat_to_drop_purple_and_neon(self) -> None:
        self.assertIn("flat = true", self.blocks["obsidian"])
        self.assertIn("flat = true", self.blocks["uranium"])
        for key in ("wood", "stone", "copper", "iron", "gold", "crystal"):
            self.assertIn("flat = false", self.blocks[key])

    def test_look_for_handles_bad_input(self) -> None:
        fn = self.tiers_raw[self.tiers_raw.index("function PickaxeTiers.lookFor(tier)"):self.tiers_raw.index("-- The meshes the ferry")]
        for line in (
            'if type(PickaxeTiers.LOOK) ~= "table" then',
            "local record = PickaxeTiers.forPick(key)",
            'if type(key) ~= "string" then',
            "local look = PickaxeTiers.LOOK[key]",
            'if type(look) ~= "table" then',
            "return look",
        ):
            self.assertIn(line, fn)

    def test_tools_applies_tint_and_three_trim_blocks(self) -> None:
        for line in (
            'local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))',
            "local function applyPickaxeLook(tool, tier)",
            "local look = PickaxeTiers.lookFor(tierKey)",
            "appearance.Color = tint",
            "if child:IsA(\"SurfaceAppearance\") then",
            "child:Destroy()",
            "handle.Material = material",
            "local target = tonumber(PickaxeTiers.TARGET_STUDS) or 3.3",
            "local gripX = (tonumber(Pickaxe.GRIP_FROM_CENTRE) or 0.3833) * finalSize.X",
            'trimPart("HG_Look_Wrap"',
            'trimPart("HG_Look_Collar"',
            'trimPart("HG_Look_Pommel"',
            'tool:SetAttribute("LookTrimParts", 3)',
            "applyPickaxeLook(tool, tier)",
        ):
            self.assertIn(line, self.tools)
        build = self.tools[self.tools.index("function Tools.build(id, tier)"):self.tools.index("function Tools.describe(id, tier)")]
        self.assertIn("applyPickaxeLook(tool, tier)", build)
        self.assertLess(build.index("Pickaxe.build(tier)"), build.index("applyPickaxeLook(tool, tier)"))
        self.assertLess(build.index("applyPickaxeLook(tool, tier)"), build.index("return tool"))

    def test_beta_and_map_copies_match(self) -> None:
        self.assertEqual(TIERS.read_bytes(), MAP_TIERS.read_bytes())
        self.assertEqual(TOOLS.read_bytes(), MAP_TOOLS.read_bytes())


if __name__ == "__main__":
    unittest.main()
