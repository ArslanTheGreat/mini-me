# PICKAXE-VFX-BUILD - the three-hit pickaxe combo

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

**Ours to do in the build chat:** the `VillageSnipeHud` pick label clamp fix; `ROMAN` must go to I-VIII.

Animation only: **no trail, no light, no aura, no impact** change in this pass. The tier gaps in
`PickaxeLadder` stay as they are.

## What Master asked
"for the pickaxe it should be a total of 3 moves that come in succession like hitting from different angles then repeat
and not that fast rn its like doing a crazy movement fast"

The single 5-key swing is replaced by **three 7-key strikes at 30 fps, 20 frames each, contact on frame 7**
(frames `0 / 5 / 7 / 9 / 12 / 16 / 20`, contact at 0.2333 s). Each strike ends in its own hold before the next
wind-up. Three strikes then loop back to strike 1.

## The three strikes
Angles are degrees, with the same signs as `PickaxeClip.luau`: shoulder pitch positive is forward/up, shoulder roll
negative is across the body, elbow negative is folded, wrist positive is bent forward, waist positive is chest to the
character's left. Add `RightWrist` (part `RightHand`) to `PickaxeClip.JOINTS`; the old clip had no wrist joint.
Strike 1 follows the owner's mining clip (`g-8860` `f9`-`f13`): the burst is low and in front and the pick is still
down after contact. The contact sheet cannot resolve three separate angles, so strikes 2 and 3 are authored.

### Strike 1 - down and across, shoulder pitch dominant
| frame | RightShoulder | RightShoulderRoll | RightElbow | RightWrist | Waist |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | -10 | +2 | 0 |
| 5 | +58 | +8 | -52 | -14 | -6 |
| **7** | **-44** | **-24** | **-34** | **+12** | **+20** |
| 9 | -52 | -14 | -54 | +16 | +20 |
| 12 | -40 | -8 | -64 | +12 | +14 |
| 16 | -24 | -4 | -48 | +6 | +8 |
| 20 | -14 | 0 | -36 | +2 | +4 |

Pitch travels 110 deg (+58 to -52) against 32 deg of roll. Contact is low, forward and across.

### Strike 2 - wider side arc, shoulder roll dominant, torso twisting the other way
| frame | RightShoulder | RightShoulderRoll | RightElbow | RightWrist | Waist |
| --- | --- | --- | --- | --- | --- |
| 0 | -14 | 0 | -36 | +2 | +4 |
| 5 | +24 | +42 | -56 | -10 | -20 |
| **7** | **-6** | **-68** | **-28** | **+8** | **-30** |
| 9 | -6 | -78 | -42 | +12 | -32 |
| 12 | -8 | -56 | -58 | +10 | -22 |
| 16 | -8 | -30 | -52 | +6 | -12 |
| 20 | -6 | -16 | -42 | +3 | -6 |

Roll travels 120 deg (+42 to -78) against 30 deg of pitch. Waist goes negative (-20 to -32), the other way from
strike 1's positive (+20).

### Strike 3 - short chopping hit, more elbow and wrist, less shoulder
| frame | RightShoulder | RightShoulderRoll | RightElbow | RightWrist | Waist |
| --- | --- | --- | --- | --- | --- |
| 0 | -6 | -16 | -42 | +3 | -6 |
| 5 | +16 | -8 | -78 | -26 | +2 |
| **7** | **-8** | **-12** | **-24** | **+38** | **+12** |
| 9 | -10 | -10 | -44 | +46 | +12 |
| 12 | -8 | -6 | -56 | +28 | +8 |
| 16 | -4 | -2 | -36 | +12 | +4 |
| 20 | 0 | 0 | -10 | +2 | 0 |

Shoulder moves only 24 deg (+16 to -8), while elbow moves 54 deg (-78 to -24) and wrist 64 deg (-26 to +38).
Strike 3 ends at frame 20 in the same pose as strike 1 frame 0, so the loop is exact.

## Holds and full combo
Each recovery (frame 20) ends in a hold before the next wind-up:
- Strike 1 hold: **28 frames** (0.9333 s).
- Strike 2 hold: **30 frames** (1.0000 s).
- Strike 3 hold: **32 frames** (1.0667 s).

Every hold is longer than the widest tier gap alone: wood is 0.900 s = **27 frames**, uranium is 0.703 s = **21.1
frames** (`PickaxeLadder.luau:58-59, 65-72`, unchanged). Each strike period is the 20-frame clip plus its hold:
48, 50 and 52 frames. **Full combo = 150 frames = 5.000 s.** Contacts fall at frames 7, 55 and 105 (0.2333,
1.8333, 3.5000 s); the first contact of the next loop is at frame 157 (5.2333 s).

## The loop
Keep swinging and the player sees **1 -> 2 -> 3 -> 1 -> 2 -> 3 in that exact order, never random**, with the
28/30/32-frame holds between strikes; each hold is the follow-through pose, and the next wind-up starts from that
pose with no snap back to the idle rest pose in between (frame 20 of each strike equals frame 0 of the next;
strike 3 frame 20 equals strike 1 frame 0).

## Build wiring (animation only)
- `PickaxeClip.luau`: replace the single `KEYS` table (lines 74-80) with `STRIKES` holding these three 7-key tables
  and `HOLD_FRAMES = { 28, 30, 32 }`, `FULL_COMBO_FRAMES = 150`, `FULL_COMBO_SECONDS = 150 / 30`. Keep
  `PickaxeClip.KEYS` as the first strike's table so the existing writer can read it; `sampleInto` takes the strike
  index (or the swing loop selects the strike table). Add `RightWrist` to `JOINTS` and write
  `RightHand` rotation from it in `poseAt`/`sampleInto`. Do not change the 20-frame clip length, 30 fps, contact
  frame 7, tier gaps, trail, light, aura or impact.
- `PickaxeSwing.luau`: keep a per-character strike index (1, 2, 3). At the end of each 20-frame clip hold the last
  pose for that strike's hold frames, then start the next wind-up from the next strike's frame 0. Fire one blow on
  each contact frame 7. After strike 3 + its hold, wrap to strike 1. Reset the index to 1 when a swing is stopped or
  the character dies/leaves. No rest pose between strikes.
- Contradiction in the repo's own tool, fixed here: `scripts/pickaxe_swing_clip.py` now reads `PickaxeClip.KEYS`
  from `src/shared/PickaxeClip.luau`; its old literal 74 / -84 / -92 table is gone. `scripts/test/test_pickaxe_build.py`
  checks that the writer's parsed keys, generated frame times and contact rotations match `PickaxeClip.KEYS`, and
  that a changed source angle changes what it reads, so the script angles and `KEYS` cannot drift.
- Contradiction in game source, **not edited here** (desk does not edit `src`, per `docs/START-HERE.md`): exact
  change for the build chat in `projects/hidden-gems-beta/src/client/VillageSnipeHud.luau`:
  - line 23: `local ROMAN = { "I", "II", "III", "IV", "V", "VI", "VII", "VIII" }`
  - line 483: `pickLabel.Text = "PICK " .. (ROMAN[math.clamp(pick, 1, 8)] or "I")`
  The label clamp must stop at five because `PickaxeLadder` has eight rungs; this shows all eight.

## Proof (Play)
- Print each contact: `strike=1/2/3 frame=7` at 0.2333 s, 1.8333 s, 3.5000 s, then strike 1 again at 5.2333 s;
  `HG_ComboStrike` cycles 1, 2, 3, 1; total loop reads 150 frames / 5.000 s. One frame near each contact shows the
  three distinct angles; one frame during a hold shows the pick still at the follow-through pose, not idle.
- Frame check: strike 1 contact shows shoulder pitch dominant (shoulder -44, waist +20); strike 2 shows roll
  dominant (roll -68, waist -30); strike 3 shows short chop with elbow/wrist (elbow -24, wrist +38, shoulder -8).
- No trail, light, aura, impact or tier-gap change in this pass.

## Contradiction record
- `scripts/pickaxe_swing_clip.py` now reads `PickaxeClip.KEYS` (currently frames 0/4/7/12/20; strike 1 contact frame 7
  is shoulder pitch -30, roll -40, elbow -45, waist 30) instead of the stale 74 / -84 / -92 table. The check is in
  `scripts/test/test_pickaxe_build.py`.
- `VillageSnipeHud.luau` still caps the pick label at five while `PickaxeLadder` has eight rungs; the desk must not
  edit `src`, so the exact two-line change is written above for the build chat.
