# The swing retime: tried in pass 166, taken out in pass 167

Pass 166 read the owner's clip (681 frames at 30 fps, one segment 1.03 s, another 0.83 s) and stretched the swing
from 20 frames to **33 frames at 30 fps = 1.10 s**, on the reasoning that a swing copied from a clip should be that
long. The owner then repeated his own spec in his own words: **20 frames at 30 fps, contact on frame 7
(0.2333 s)**. His spec wins, so the retime came out in pass 167. This page is the record of the 33-frame numbers;
they are not live anywhere else. The ladder's split - a better pick shortens the gap, never the clip - stayed.

## The timing that was tried, for the record

33 frames at 30 fps = 1.10 s, contact on frame 12 at 0.4000 s, follow from frame 20 at 0.6667 s.

| phase | frame | second |
| --- | --- | --- |
| idle, start of the wind-up | 0 | 0.0000 |
| chamber, end of the wind-up | 6 | 0.2000 |
| **contact**, 35% of the swing | **12** | **0.4000** |
| follow-through starts | 20 | 0.6667 |
| recover ends, back to idle | 33 | 1.1000 |

The phase split: wind-up 6 frames, strike 6, follow 8, recover 13 - 33 in total.

## Where it is written

| file | live now (pass 167) |
| --- | --- |
| `src/shared/PickaxeClip.luau` | `LENGTH_FRAMES` 20, `LENGTH` 20/30, `CONTACT_FRAME` 7, `CONTACT_TIME` 7/30, `FOLLOW_FRAME` 12, the four phase rows 4/3/5/8, and the five key frames 0 / 4 / 7 / 12 / 20. Every other file reads these. |
| `src/shared/PickaxeIK.luau` | `PATH` frames 4 / 7 / 12, and `CLIP_FRAMES = 20` / `CLIP_SECONDS = 20/30`. |
| `src/shared/PickaxeLadder.luau` | the fixed clip length, and the per-rung `gap` from 0.900 s to 0.703 s with the floor at 0.70 s, past the clip's own 0.667 s. |
| `src/shared/PickaxeTiers.luau` | `HIT_INTERVAL` is the base gap (0.900), and each tier carries `gap` and `clip`. |
| `src/shared/Config.luau` | `toolSwingGap` is eight gaps from the ladder. |
| `src/shared/PickaxeJuice.luau`, `src/client/*` | comments and the trail window description only; the window is frames 0 to 12, read from the clip. |

The blow lands on the contact frame, frame 7 at 0.2333 s.

## The tier shortens the gap, not the clip

The speed column used to shorten the animation: at 1.42 the 33-frame clip would play in about 23 frames, and a higher
cap would blur it. Pass 166 splits the two things:

- **the clip is fixed at 0.667 s on every rung**, and
- **the tier shortens the gap between swings**, so a better pick swings *sooner*, not *faster*.

The gap is the base 0.900 s over the speed multiplier, floored at **0.70 s**, which is past the clip's own 0.667 s, so
the next wind-up starts after the last follow-through has ended.

| # | pick | speed | gap between swings |
| --- | --- | --- | --- |
| 1 | Wood | 1.00 | 0.900 s |
| 2 | Stone | 1.03 | 0.874 s |
| 3 | Copper | 1.07 | 0.841 s |
| 4 | Iron | 1.11 | 0.811 s |
| 5 | Gold | 1.15 | 0.783 s |
| 6 | Crystal | 1.19 | 0.756 s |
| 7 | Obsidian | 1.24 | 0.726 s |
| 8 | Uranium | 1.28 | 0.703 s |

Clip length per rung: **0.667 s on all eight.**

## What the studio chat re-deploys

The code: `PickaxeClip`, `PickaxeIK`, `PickaxeLadder`, `PickaxeTiers`, `PickaxeJuice`, `Config`, `PickaxeSwing`,
`PickaxeJuiceClient`, `MineLifeClient` - in the place that is `ReplicatedStorage.Shared` for the first seven and
`StarterPlayer.StarterPlayerScripts.BetaClient` for the last two.

The uploaded Animation asset `74454413073147` was built for the old length. The clip plays from the keys in
`PickaxeSwing`, and the asset loads 0 keyframes, so nothing breaks without it; re-upload `scripts/pickaxe_swing_clip.py`
only if the owner wants the asset to match.

## Tests

`scripts/test/test_pickaxe_retime.py` - 9 tests, offline: 33 frames at 30 fps on every rung, contact at 0.400 s and
its 35% share, the four phases covering the clip, the keys on the new frames, the IK on the same frames and the new
clip length, the clip fixed across the ladder, the gap shrinking and never under 0.42 s, the gap following the speed
curve, the speed column feeding the gap and nothing else, and no live file still quoting the old timing.

Historical pass logs (`RESUME.md`'s dated entries, `plans/QUEUE-BUILD.md`, `captures/p15x`) keep their old numbers on
purpose: they are the record of what was measured then.
