# The swing retime (pass 166)

The owner read his own swing clip: **681 frames at 30 fps, one segment 1.03 s and another 0.83 s, so about one
second.** Ours was 20 frames at 30 fps = **0.667 s** - two thirds of the clip's length. That is why the swing read
quick and weightless.

## The new timing

The clip is **33 frames at 30 fps = 1.10 s**. The contact keeps the same share of the swing, 35%, and the four phases
and the contact beat stay; only the times change.

| phase | frame | second |
| --- | --- | --- |
| idle, start of the wind-up | 0 | 0.0000 |
| chamber, end of the wind-up | 6 | 0.2000 |
| **contact**, 35% of the swing | **12** | **0.4000** |
| follow-through starts | 20 | 0.6667 |
| recover ends, back to idle | 33 | 1.1000 |

The phase split: wind-up 6 frames, strike 6, follow 8, recover 13 - 33 in total.

## Where it is written

| file | what changed |
| --- | --- |
| `src/shared/PickaxeClip.luau` | `LENGTH_FRAMES` 33, `LENGTH` 33/30, `CONTACT_FRAME` 12, `CONTACT_TIME` 0.4000, `FOLLOW_FRAME` 20, the four phase rows, and the five key frames 0 / 6 / 12 / 20 / 33. The angles are untouched. |
| `src/shared/PickaxeIK.luau` | `PATH` frames 6 / 12 / 20, and `CLIP_FRAMES = 33` / `CLIP_SECONDS = 33/30` so the sample clamps to the new end. |
| `src/shared/PickaxeLadder.luau` | the fixed clip length and the per-rung `gap`. |
| `src/shared/PickaxeTiers.luau` | `HIT_INTERVAL` is now the base gap (0.750), and each tier carries `gap` and `clip`. |
| `src/shared/Config.luau` | `toolSwingGap` is eight gaps from the ladder, not five 0.4s. |
| `src/shared/PickaxeJuice.luau`, `src/client/PickaxeJuiceClient.luau`, `src/client/MineLifeClient.luau` | comments and the trail window description only; the trail still runs frames 0 to 12, which is now the strike up to the contact. |

`PickaxeSwing` and `PickaxeClip` read the constants, so the blow still lands on the contact frame - it is now frame 12
at 0.4000 s instead of frame 7 at 0.2333 s.

## The tier shortens the gap, not the clip

The speed column used to shorten the animation: at 1.42 the 33-frame clip would play in about 23 frames, and a higher
cap would blur it. Pass 166 splits the two things:

- **the clip is fixed at 1.10 s on every rung**, and
- **the tier shortens the gap between swings**, so a better pick swings *sooner*, not *faster*.

The gap is the base 0.750 s over the speed multiplier, floored so it never drops under **0.42 s**, which is past the
contact at 0.400 s, so two swings can never overlap the strike.

| # | pick | speed | gap between swings |
| --- | --- | --- | --- |
| 1 | Wood | 1.00 | 0.750 s |
| 2 | Stone | 1.05 | 0.714 s |
| 3 | Copper | 1.10 | 0.682 s |
| 4 | Iron | 1.15 | 0.652 s |
| 5 | Gold | 1.21 | 0.620 s |
| 6 | Crystal | 1.27 | 0.591 s |
| 7 | Obsidian | 1.34 | 0.560 s |
| 8 | Uranium | 1.42 | 0.528 s |

Clip length per rung: **1.10 s on all eight.**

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
