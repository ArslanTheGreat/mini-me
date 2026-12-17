"""Pass 2 round 7: non-gem Neon was still in the VillageCavern source, not only fixed at runtime.

Fresh fault (topic 4): the lantern bulb, mouth crest, arena brazier bowl, mouth lamp and shaft
lantern were Enum.Material.Neon in the source; only the runtime MoodLight pass turned them to
Glass. The rule says Neon only on gems, shards and effects, so they are Glass in the source now,
in BETA and in the patched HL/LM map copy. Neon stays on the seam Core and the Crack glow strips.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

CAVERN = h.BETA / "server" / "VillageCavern.luau"
CAVERN_MAP = h.MAP / "Server" / "VillageCavern.luau"

PARTS = (
    ('local bulb = part(parent, "Lantern"', "Lantern bulb"),
    ('local crest = part(mouth, "Crest"', "Crest"),
    ('local bowl = part(model, "Brazier bowl"', "Brazier bowl"),
    ('local mouthLamp = part(mouthModel, "Mouth lamp"', "Mouth lamp"),
    ('local lamp = part(shaft, "Shaft lantern"', "Shaft lantern"),
)


def neon_parts(src: str) -> list[str]:
    found = []
    lines = src.splitlines()
    for i, line in enumerate(lines):
        if "Enum.Material.Neon" in line.split("--", 1)[0]:
            window = "\n".join(lines[max(0, i - 8):i + 1])
            if '"Crack glow"' in window:
                found.append("Crack glow")
            elif 'local core = part(model, "Core"' in window:
                found.append("Core")
            else:
                found.append(f"line {i + 1}: {line.strip()[:80]}")
    return found


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class NeonOnlyOnGemsAndEffectsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = h.text(CAVERN)

    def test_lamp_parts_are_glass_not_neon(self) -> None:
        for needle, label in PARTS:
            self.assertIn(needle, self.src, f"{label} part line is missing")
            line = self.src[self.src.index(needle):]
            line = line[:line.index("\n")]
            self.assertIn("Enum.Material.Glass", line, f"{label} is not Glass in source")
            self.assertNotIn("Neon", line, f"{label} is still Neon in source")

    def test_neon_stays_only_on_core_and_crack_glow(self) -> None:
        self.assertEqual(sorted(set(neon_parts(self.src))), ["Core", "Crack glow"],
                         f"unexpected Neon part in VillageCavern: {neon_parts(self.src)}")

    def test_glass_material_and_colours_hold(self) -> None:
        for needle, label in PARTS:
            line = self.src[self.src.index(needle):]
            line = line[:line.index("\n")]
            m = re.search(r"Color3\.fromRGB\((\d+), (\d+), (\d+)\)", line)
            self.assertIsNotNone(m, f"{label} colour missing")
            assert m is not None
            colour = tuple(int(x) for x in m.groups())
            self.assertLessEqual(h.luma(colour), h.MAX_LUMA, f"{label} {colour} luma {h.luma(colour):.2f}")

    def test_both_copies_hold_glass_lamps_and_kept_neon(self) -> None:
        for path in (CAVERN, CAVERN_MAP):
            src = h.text(path)
            for needle, label in PARTS:
                self.assertIn(needle, src, f"{path.parent.parent.name}: {label} missing")
                line = src[src.index(needle):]
                line = line[:line.index("\n")]
                self.assertIn("Enum.Material.Glass", line, f"{path.parent.parent.name}: {label} not Glass")
                self.assertNotIn("Neon", line, f"{path.parent.parent.name}: {label} still Neon")
            self.assertEqual(sorted(set(neon_parts(src))), ["Core", "Crack glow"],
                             f"{path.parent.parent.name}: Neon left on another part: {neon_parts(src)}")


if __name__ == "__main__":
    unittest.main()
