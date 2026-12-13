"""The swing retime, offline: 33 frames at 1.10 s, contact at 0.400 s, and the tier shortens the gap, not the clip.

`PickaxeClip` holds the timing, `PickaxeIK` the same frames, and `PickaxeLadder` the per-rung gap. These tests read
every number out of those files and hold them to the retime, then check that the tier's speed column now feeds the
gap and nothing else, and that no live file still quotes the old 20-frame timing.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"
CLIP = (SHARED / "PickaxeClip.luau").read_text(encoding="utf-8")
IK = (SHARED / "PickaxeIK.luau").read_text(encoding="utf-8")
LADDER = (SHARED / "PickaxeLadder.luau").read_text(encoding="utf-8")
TIERS = (SHARED / "PickaxeTiers.luau").read_text(encoding="utf-8")
CONFIG = (SHARED / "Config.luau").read_text(encoding="utf-8")

ROW = re.compile(
    r'\{ key = "(\w+)", name = "([^"]+)", price = (\d+), glimmer = (\d+), speed = ([\d.]+), '
    r"gap = ([\d.]+), glow = \{ (\d+), (\d+), (\d+) \}, borrow = \"(\w+)\" \}")


def number(text: str, name: str) -> float:
    match = re.search(rf"{name} = ([\d.]+)", text)
    assert match, name
    return float(match.group(1))


FPS = number(CLIP, "PickaxeClip.FPS")
LENGTH_FRAMES = number(CLIP, "PickaxeClip.LENGTH_FRAMES")
CONTACT_FRAME = number(CLIP, "PickaxeClip.CONTACT_FRAME")
FOLLOW_FRAME = number(CLIP, "PickaxeClip.FOLLOW_FRAME")
GAP_BASE = number(LADDER, "PickaxeLadder.GAP_BASE")
GAP_MIN = number(LADDER, "PickaxeLadder.GAP_MIN")


def fraction(text: str, name: str) -> float:
    """Read `Name = a / b` and give the seconds, not the numerator."""
    match = re.search(rf"{name} = ([\d.]+) / ([\d.]+)", text)
    assert match, name
    return float(match.group(1)) / float(match.group(2))


CLIP_SECONDS = fraction(LADDER, "PickaxeLadder.CLIP_SECONDS")
CLIP_LENGTH = fraction(CLIP, "PickaxeClip.LENGTH")


def rows() -> list[dict]:
    return [{"key": m.group(1), "speed": float(m.group(5)), "gap": float(m.group(6))} for m in ROW.finditer(LADDER)]


ROWS = rows()


class RetimeTest(unittest.TestCase):
    def test_the_clip_is_one_point_one_seconds_of_thirty_three_frames(self) -> None:
        self.assertEqual(30, FPS)
        self.assertEqual(33, LENGTH_FRAMES)
        self.assertAlmostEqual(1.1, LENGTH_FRAMES / FPS, places=4)
        self.assertAlmostEqual(1.1, CLIP_SECONDS, places=4)

    def test_contact_is_frame_twelve_at_four_hundred_milliseconds(self) -> None:
        self.assertEqual(12, CONTACT_FRAME)
        self.assertAlmostEqual(0.400, CONTACT_FRAME / FPS, places=4)
        self.assertTrue(0.33 <= CONTACT_FRAME / LENGTH_FRAMES <= 0.38,
                        "the contact keeps its 35% share of the swing")

    def test_the_four_phases_cover_the_whole_clip(self) -> None:
        phases = re.search(r"PickaxeClip\.PHASES = \{(.*?)\n\}", CLIP, re.S).group(1)
        names = re.findall(r'name = "(\w+)", frames = (\d+), first = (\d+), last = (\d+)', phases)
        self.assertEqual(["windup", "strike", "follow", "recover"], [n for n, *_ in names])
        self.assertEqual(33, sum(int(frames) for _, frames, _a, _b in names))
        last = [int(b) for *_r, b in names]
        self.assertEqual(33, last[-1])
        self.assertEqual(12, sum(int(f) for _n, f, _a, _b in names[:2]), "wind-up plus strike ends on the contact")
        self.assertEqual(20, FOLLOW_FRAME, "the follow starts on frame 20")

    def test_the_keys_sit_on_the_retimed_frames(self) -> None:
        frames = [int(f) for f in re.findall(r"\{ frame = (\d+), RightShoulder", CLIP)]
        self.assertEqual([0, 6, 12, 20, 33], frames)

    def test_the_ik_path_uses_the_same_frames_and_the_clip_length(self) -> None:
        path = [int(f) for f in re.findall(r"\{ frame = (\d+), pos =", IK)]
        self.assertEqual([6, 12, 20], path)
        self.assertIn("PickaxeIK.CLIP_FRAMES = 33", IK)
        self.assertIn("PickaxeIK.CLIP_SECONDS = 33 / 30", IK)
        self.assertNotIn("20 / 30", IK, "the IK still carries the old clip length")

    def test_the_clip_is_the_same_on_every_rung(self) -> None:
        self.assertIn("PickaxeLadder.CLIP_SECONDS = 33 / 30", LADDER)
        self.assertIn("function PickaxeLadder.clipFor(_pick: number): number", LADDER)
        self.assertIn("return PickaxeLadder.CLIP_SECONDS", LADDER)
        self.assertIn("clip = Ladder.CLIP_SECONDS", TIERS)
        self.assertNotIn("CLIP_SECONDS * row.speed", TIERS + LADDER, "a tier must not shorten the clip")
        self.assertNotIn("LENGTH / ", TIERS + LADDER)

    def test_the_gap_shrinks_as_the_tiers_rise_and_never_under_the_floor(self) -> None:
        self.assertEqual(8, len(ROWS))
        gaps = [row["gap"] for row in ROWS]
        for before, after in zip(gaps, gaps[1:]):
            self.assertLess(after, before, f"a better pick swings sooner: {gaps}")
        for gap in gaps:
            self.assertGreaterEqual(gap, 0.42, "no gap may go under 0.42 s")
        self.assertGreaterEqual(GAP_MIN, 0.42)
        self.assertGreater(GAP_MIN, 0.400, "the floor must sit past the contact at 0.400 s")
        self.assertAlmostEqual(0.750, GAP_BASE, places=3)
        self.assertAlmostEqual(0.750, gaps[0], places=3)
        self.assertAlmostEqual(0.528, gaps[-1], places=3)

    def test_the_gap_follows_the_speed_curve(self) -> None:
        for row in ROWS:
            self.assertGreaterEqual(row["gap"], GAP_MIN)
            self.assertAlmostEqual(GAP_BASE / row["speed"], row["gap"], delta=0.002,
                                   msg=f"{row['key']}: the gap should be the base over the speed")
        self.assertIn("function PickaxeLadder.gapFor(pick: number): number", LADDER)
        self.assertIn("return math.max(PickaxeLadder.GAP_MIN, math.min(PickaxeLadder.GAP_BASE, row.gap))", LADDER)

    def test_the_speed_column_feeds_the_gap_and_nothing_else(self) -> None:
        self.assertIn("gap = Ladder.gapFor(i)", TIERS)
        self.assertIn("PickaxeTiers.HIT_INTERVAL = Ladder.GAP_BASE", TIERS)
        self.assertIn("toolSwingGap = { PickaxeLadder.gapFor(1)", CONFIG)
        # nothing in the clip, the IK or the tiers multiplies a duration by the speed column
        for text, name in ((CLIP, "PickaxeClip"), (IK, "PickaxeIK")):
            self.assertNotIn("speed", text.lower().replace("speed down", ""), f"{name} must not read a speed column")
        self.assertNotIn("row.speed *", TIERS)

    def test_no_live_file_still_quotes_the_old_timing(self) -> None:
        scope = []
        scope += list((SHARED).glob("*.luau"))
        scope += list((ROOT / "projects/hidden-gems-beta/src/client").glob("*.luau"))
        scope += [ROOT / "scripts/pickaxe_swing_clip.py"]
        scope += list((ROOT / "docs").glob("*.md"))
        scope += list((ROOT / "projects/hidden-gems-beta/docs").glob("*.md"))
        scope += [ROOT / "projects/hidden-gems/assets/cc0/grab3d/pickaxe/README.md"]
        # the one file allowed to quote the old timing is the record of the change itself
        allowed = {ROOT / "docs/SWING-RETIME.md"}
        bad = []
        for path in scope:
            if path in allowed:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for token in ("20 frames", "0.2333", "20-frame"):
                if token in text:
                    bad.append(f"{path.relative_to(ROOT)}: {token}")
        self.assertEqual([], bad, "a live file still quotes the old timing")
        self.assertIn(ROOT / "docs/SWING-RETIME.md", allowed, "only the retime record may quote the old numbers")


if __name__ == "__main__":
    unittest.main()
