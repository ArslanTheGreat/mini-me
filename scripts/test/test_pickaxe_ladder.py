"""The pickaxe ladder, offline: one table is the truth, and nothing may drift from it.

`src/shared/PickaxeLadder.luau` holds the eight rungs. `PickaxeTiers.tiers`, `PickaxeJuice.PROFILES` and
`Config.economy.pickPrice` all read it. These tests read the ladder out of the file and check the curve, the meshes
and the colours, then check that the three readers still read the ladder and do not keep a copy of their own.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"
LADDER = (SHARED / "PickaxeLadder.luau").read_text(encoding="utf-8")
TIERS = (SHARED / "PickaxeTiers.luau").read_text(encoding="utf-8")
JUICE = (SHARED / "PickaxeJuice.luau").read_text(encoding="utf-8")
CONFIG = (SHARED / "Config.luau").read_text(encoding="utf-8")

ROW = re.compile(
    r'\{ key = "(\w+)", name = "([^"]+)", price = (\d+), glimmer = (\d+), speed = ([\d.]+), '
    r"gap = ([\d.]+), glow = \{ (\d+), (\d+), (\d+) \}, borrow = \"(\w+)\" \}")


def rows() -> list[dict]:
    out = []
    for match in ROW.finditer(LADDER):
        key, name, price, glimmer, speed, gap, r, g, b, borrow = match.groups()
        out.append({"key": key, "name": name, "price": int(price), "glimmer": int(glimmer),
                    "speed": float(speed), "gap": float(gap), "glow": (int(r), int(g), int(b)), "borrow": borrow})
    return out


def owned() -> dict[str, int]:
    block = re.search(r"PickaxeLadder\.OWNED_MESHES = \{(.*?)\}", LADDER, re.S).group(1)
    return {key: int(value) for key, value in re.findall(r"(\w+) = (\d+),", block)}


ROWS = rows()
OWNED = owned()
MAX_SPEED = float(re.search(r"PickaxeLadder\.MAX_SPEED = ([\d.]+)", LADDER).group(1))
MAX_TIER = int(re.search(r"PickaxeLadder\.MAX_TIER = (\d+)", LADDER).group(1))
WANTED = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
OLD_NAMES = ["starter", "steel", "titanium", "void"]


class LadderTest(unittest.TestCase):
    def test_eight_rows_in_the_order_the_clip_shows(self) -> None:
        self.assertEqual(WANTED, [row["key"] for row in ROWS])
        self.assertEqual(8, MAX_TIER)
        self.assertEqual(8, len(ROWS))

    def test_the_price_always_rises(self) -> None:
        prices = [row["price"] for row in ROWS]
        self.assertEqual(0, prices[0], "the first rung is the free one")
        for before, after in zip(prices, prices[1:]):
            self.assertLess(before, after, f"prices must rise: {prices}")
        glimmer = [row["glimmer"] for row in ROWS]
        for before, after in zip(glimmer, glimmer[1:]):
            self.assertLess(before, after, f"glimmer must rise: {glimmer}")
        ratios = [b / a for a, b in zip(prices[1:], prices[2:])]
        for ratio in ratios:
            self.assertTrue(2.0 <= ratio <= 3.0, f"each rung about 2 to 3 times the last, got {ratio:.2f}")

    def test_the_speed_always_rises_and_stops_short_of_a_blur(self) -> None:
        speeds = [row["speed"] for row in ROWS]
        for before, after in zip(speeds, speeds[1:]):
            self.assertLess(before, after, f"a better pick is faster: {speeds}")
        for speed in speeds:
            self.assertLessEqual(speed, MAX_SPEED, f"{speed} is over the cap of {MAX_SPEED}")
        self.assertLessEqual(MAX_SPEED, 1.5)
        # pass 166: the speed column no longer touches the clip, so it cannot blur it; it only shortens the gap
        gaps = [row["gap"] for row in ROWS]
        for before, after in zip(gaps, gaps[1:]):
            self.assertLess(after, before, f"a better pick swings sooner: {gaps}")
        for gap in gaps:
            self.assertGreaterEqual(gap, 0.42, "no gap may go under 0.42 s")

    def test_every_rung_borrows_one_of_the_five_meshes_we_own(self) -> None:
        self.assertEqual(5, len(OWNED), "five meshes, one per old tier")
        for row in ROWS:
            self.assertIn(row["borrow"], OWNED, f"{row['key']} borrows a mesh we do not own")
            self.assertGreater(OWNED[row["borrow"]], 0)
        used = {row["borrow"] for row in ROWS}
        self.assertEqual(set(OWNED), used, "every owned mesh should mean at least one rung")

    def test_every_glow_colour_is_a_real_colour(self) -> None:
        for row in ROWS:
            for channel in row["glow"]:
                self.assertGreaterEqual(channel, 0)
                self.assertLessEqual(channel, 255)
            self.assertNotEqual((0, 0, 0), row["glow"], f"{row['key']} must be visible")

    def test_the_juice_profiles_and_the_tiers_read_the_ladder(self) -> None:
        self.assertIn("require(script.Parent:WaitForChild(\"PickaxeLadder\"))", TIERS)
        self.assertIn("require(script.Parent:WaitForChild(\"PickaxeLadder\"))", JUICE)
        self.assertIn("PickaxeLadder.prices()", CONFIG)
        # no copy of the glow colours or the names left behind, which is how the two drift apart
        for old in OLD_NAMES:
            self.assertNotIn(f'"{old}"', JUICE.replace("-- ", "# "), f"PickaxeJuice still names {old}")
            self.assertNotIn(f'{old} = {{ key', JUICE, f"PickaxeJuice still holds a {old} profile")
        self.assertNotIn("PROFILES = {\n\tstarter", JUICE)
        self.assertIn("PickaxeJuice.ORDER = PickaxeLadder.order()", JUICE)
        self.assertIn("for i, row in ipairs(PickaxeLadder.rows)", JUICE)
        self.assertIn("for i, row in ipairs(Ladder.rows)", TIERS)
        # and the old five prices are gone from Config
        self.assertNotIn("shards = 2400", CONFIG)

    def test_the_trail_climbs_from_the_first_rung_to_the_last(self) -> None:
        self.assertIn("trailWidth = 1.00 + 0.50 * k", JUICE)
        self.assertIn("aura = 0.25 + 0.35 * k", JUICE)
        self.assertIn("trailLife = 0.18 + 0.12 * k", JUICE)


if __name__ == "__main__":
    unittest.main()
