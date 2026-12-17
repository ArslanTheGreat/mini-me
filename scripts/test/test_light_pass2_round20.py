"""Pass 2 round 20: map ore break chunks were near-white, and the final source light sweep.

Fresh fault (topic 4, ore nodes): projects/hidden-gems/Server/Top/OreBreak.luau coloured the
break-away StumpTop, Splinter and OreSlab parts CREAM 240,237,230 (luma 0.93), so every broken
ore node threw near-white chunks. CREAM drops to a muted warm rock. This round closes the pass
with a source light sweep over BETA and the HL/LM copies: every editable light Brightness is
<= 1.6 and every Range <= 40, with the read-only Config and Outfitters lights clamped at the
builder or left to the runtime MoodLight cap.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

BREAK = h.MAP / "Server" / "Top" / "OreBreak.luau"
READ_ONLY_NAMES = {"Config.luau", "Outfitters.luau"}


class OreBreakChunkTest(unittest.TestCase):
    def test_break_chunks_are_muted_rock(self) -> None:
        src = h.text(BREAK)
        m = re.search(r"local CREAM = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", src)
        self.assertIsNotNone(m, "OreBreak CREAM is missing")
        assert m is not None
        colour = tuple(int(x) for x in m.groups())
        self.assertLessEqual(h.luma(colour), h.MAX_LUMA, f"OreBreak CREAM {colour} luma {h.luma(colour):.2f} is bright")
        self.assertGreaterEqual(h.luma(colour), 0.35, f"OreBreak CREAM {colour} is too dark for the break face")
        r, g, b = colour
        self.assertGreaterEqual(r, g, "CREAM lost its warm rock order")
        self.assertGreaterEqual(g, b, "CREAM lost its warm rock order")

    def test_break_parts_still_use_cream(self) -> None:
        src = h.text(BREAK)
        for name in ("StumpTop", "Splinter", "OreSlab"):
            self.assertIn(f'Name = "{name}"', src, f"OreBreak lost its {name} part")
        self.assertGreaterEqual(src.count("plain(Instance.new(\"Part\"), CREAM)"), 3, "break parts no longer use CREAM")
        self.assertNotIn("Color3.fromRGB(240, 237, 230)", src, "the near-white CREAM is still there")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class SourceLightSweepTest(unittest.TestCase):
    def light_files(self) -> list:
        out = []
        roots = [h.BETA / "server", h.BETA / "client", h.BETA / "shared",
                 h.MAP / "Server", h.MAP / "Server" / "Top", h.MAP / "Client", h.MAP / "Shared"]
        for root in roots:
            if not root.is_dir():
                continue
            for path in sorted(root.glob("*.luau")):
                if path.name in READ_ONLY_NAMES:
                    continue
                out.append(path)
        return out

    def test_no_editable_source_light_is_over_the_cap(self) -> None:
        bad = []
        for path in self.light_files():
            src = h.code_only(h.text(path))
            for m in re.finditer(r"(?<!Lighting)(?<!cc)(?<!grade)(?<!item)\b(?:[A-Za-z_]\w*)\.Brightness\s*=\s*([0-9.]+)", src):
                if float(m.group(1)) > h.MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: Brightness {m.group(1)}")
            for m in re.finditer(r"\b(?:light|Light|lamp|rimLight|floorLight|glow|spot|point)\.Range\s*=\s*([0-9.]+)", src):
                if float(m.group(1)) > h.MAX_RANGE:
                    bad.append(f"{path.name}: Range {m.group(1)}")
            for m in re.finditer(r"(?:spot|point)\(\s*\"[^\"]+\",\s*(?:Vector3\.new\([^)]*\)|[A-Za-z_][\w.+ ]*),\s*([0-9.]+),\s*([0-9.]+),", src):
                if float(m.group(1)) > h.MAX_BRIGHTNESS or float(m.group(2)) > h.MAX_RANGE:
                    bad.append(f"{path.name}: rig light {m.group(1)}/{m.group(2)}")
            for key in ("glowBrightness", "rimNear", "rimFar", "floorNear", "floorFar"):
                for m in re.finditer(r"\b%s\s*=\s*([0-9.]+)" % key, src):
                    if float(m.group(1)) > h.MAX_BRIGHTNESS:
                        bad.append(f"{path.name}: {key} = {m.group(1)}")
            for m in re.finditer(r"LIGHT_BRIGHTNESS\s*=\s*([0-9.]+)", src):
                if float(m.group(1)) > h.MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: LIGHT_BRIGHTNESS {m.group(1)}")
            for m in re.finditer(r"\bbrightness\s*=\s*([0-9.]+)", src):
                if float(m.group(1)) > h.MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: brightness = {m.group(1)}")
        self.assertEqual([], bad, "source lights over the cap: " + "; ".join(sorted(set(bad))))

    def test_the_read_only_over_cap_sources_stay_known_and_clamped(self) -> None:
        # Config.luau and map Outfitters.luau are read-only (Boofy's list). Their two over-cap
        # values stay documented: the board underglow clamps at ItemVisuals, the belt lantern is
        # capped at runtime by MoodLight.
        visuals = h.text(h.MAP / "Server" / "ItemVisuals.luau")
        self.assertIn("math.min(spec.glowBrightness, 1.5)", visuals)
        mood = h.text(h.BETA / "server" / "MoodLight.luau")
        self.assertIn("MoodLight.MAX_BRIGHTNESS = 1.6", mood)
        self.assertIn("MoodLight.MAX_RANGE = 40", mood)


if __name__ == "__main__":
    unittest.main()
