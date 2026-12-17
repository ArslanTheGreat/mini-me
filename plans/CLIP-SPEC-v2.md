# CLIP-SPEC v2 — what the owner's clips show, and what we must build

Step zero of the redo. **No pose table and no game code was changed for this page.** This page replaces the numbers
in `docs/MOVE-POSE.md`, `docs/FOOT-IK.md`, `docs/PARKOUR.md`, `docs/LANDING.md`, `docs/PICKAXE-LADDER.md` and
`docs/SWING-RETIME.md` as the target; those pages stay as the record of what was built.

## How to read this page

I had six contact sheets, not the mp4s. A sheet is **16 frames spread evenly across the whole clip, four across**,
in reading order. So sheet frame `f` sits at

    t = (f - 1) × length / 15

For example `b-8866` is 16.3 s, so its frames are **1.09 s apart** and `f6` is at 5.43 s. Sixteen frames across a
whole clip is enough to read **what happens and in what order**. It is not enough to read a foot lift, a hip drop or
a 0.7 s swing: one frame covers more time than the move.

Every number on this page carries one of three tags, and nothing else is written down:

| tag | meaning |
| --- | --- |
| **[text]** | text burned into the clip itself. A direct read, no error. |
| **[read ±]** | read off the frames against a reference (the tile grid lines behind the figure, the character's own height). The ± is the error I can defend at this frame size. |
| **[strip]** | **not measurable from a 16-frame sheet.** The clip and the seconds it needs are in the strip table at the end. No number is invented here. |

The sheets are screen recordings of a phone playing a YouTube video, 1218 × 684 for the four game sheets, so a
single figure is about **40 × 70 px**. A 3° bend of the waist moves the head about 3 px there. That is the reason for
the ± on every angle below.

**One sheet has been replaced.** `d-8868-stair` (16 frames, 2.03 s apart) is superseded by a finer cut,
**`d-8868-stairs.png`: 24 frames, six across, four down, in reading order**. The new cut does not put all 24 frames
inside 0-9 s, though: rows 1-3 (18 frames) are the stair clip and **row 4 (6 frames) is the next section**,
"Realistic Health System", with the red voxel and the red vignette. So the stair frames are read as 18 frames across
0-9 s, **0.50 s apart**, and the last row is used for section 7 only. Nothing else on this page changed.

## What each sheet shows, and which owner item it serves

| sheet | length | what it shows | item it serves |
| --- | --- | --- | --- |
| `a-8865-move8` | 12.9 s | "Realistic 8 Directional Movement": a blocky figure running the eight directions in a grey tiled arena, mostly from behind. Intro card on `f1`-`f2` (0.00-0.86 s), motion from `f3` (1.72 s). Six bullets on screen. | **1** 8-direction movement, and the lean |
| `a-8865-stride` | 1.2 s | 36 frames at 30 fps, six across, one frame is 1/30 s: the same 8-direction run, one and a bit strides, **the walk and sprint table's source**. | **1** the arm axis, the lean and the knee plane |
| `b-8866-sprint` | 16.3 s | "Realistic Sprint System": the same kind of figure sprinting in the arena with a forward lean, a stamina bar top right, dust at the start. Dark title card on `f7` (6.52 s) and `f16` (16.30 s). | **2** sprint lean, and the cadence of **1** |
| `d-8868-stair` + `d-8868-stairs` | 30.4 s | Three sections in one clip: "IK FOOT" walking up a white staircase (`f1`-`f5`, 0.00-8.11 s); "Realistic Health System" with a red voxel, a health bar and a red screen vignette (`f6`-`f12`, 10.13-22.29 s); "Realistic Landing System + Fall Damage" (`f13`-`f16`, 24.32-30.40 s). | **3** foot IK, **5** the health flash, **7** the landing tiers |
| `e-8870-r15adv` | 20.8 s | "ADVANCED R15 MOVEMENT SYSTEM": slide, slide jump, wall run, dashing, boosting, roll, afterimages, vaulting. Sections in order on the sheet: `f1` "8+ UNIQUE INPUT ACTIONS", `f2`-`f5` slide/wall run/dash, `f5`-`f9` mobile pad, `f11`-`f12` "AFTERIMAGES", `f13`-`f16` "VAULTING". | **6** parkour |
| `g-8860-seraphswing` | 22.7 s | "seraph pickaxe showcase" at night: a figure in a red jacket with a large glowing pick, and a bright particle burst low on the ground from `f9` (12.11 s) to the end. Green and orange particles cross the figure at `f5` (6.05 s). | **4** the swing, **5** hit juice |
| `h-8858-guide` | 26.0 s | "PICKAXE FULL GUIDE": a forge, then five pickaxes on frames `f6`-`f9` (8.67-13.87 s) with names and prices, a Basalt ore and a sell screen (`f10`-`f11`, 15.60-17.33 s), and a toast at `f15` (24.27 s). | **7** the tier ladder |

Two clips are still owed: **`c-8867`** (20.8 s) and **`f-8871-qte`** (23.6 s). Nothing in this page claims a number
from them. Their sections are marked "pending" below.

---

## 1. Eight-direction movement

### What the clip says in words [text]

`a-8865`, bullets on `f3`-`f16`:

- "Smooth Directional Movement System"
- "Clean transitions between animations"
- "Dynamic, fluid transitions"
- "Adjustable movement speeds"
- "Responsive character controls"
- "Fluid idle-to-motion systems"

Read plainly: the clip's own selling point is that the **transitions** are smooth and the **speed is adjustable**. It
is not selling a new walk cycle. Our version already eases the facing and the angles, so this is the one item where
we are partly right — but see the cadence below, which is where it breaks.

### The eight directions and the body angle

The clip does not hold a pose card for each direction, so the eight are read as **body yaw against the camera** while
the figure runs. Read off the frames with the wall grid behind as the vertical and the camera axis as forward:

| direction | body yaw off the camera | where it is read | tag |
| --- | --- | --- | --- |
| forward (away from camera) | 0° | `a-8865` `f3` (1.72 s), `f4` (2.58 s) | [read ±8°] |
| forward-right, forward-left | ±30° to ±50° | `a-8865` `f5`-`f8` (3.44-6.02 s) | [read ±12°] |
| right, left (across the frame) | 80° to 95° | `a-8865` `f11`-`f12` (8.59-9.45 s) | [read ±10°] |
| back (toward camera) | 180° | `a-8865` `f15`-`f16` (12.03-12.89 s) | [read ±10°] |

The four diagonals sit halfway between their neighbours, which is what our `MovePose` table already does. **The yaw
values of our table stand**: 0, ±45, ±90, ±135, 180 (`docs/MOVE-POSE.md`). The clip agrees with the shape; the sheet
cannot prove each of the eight to better than ±10°, which is why the yaw stays as it is.

What the clip **does not** do, and we do: it does not bank 8° in a strafe. I see no roll of the shoulders in the
strafe frames — the figure stays upright and turns. Our 8° bank is our invention. Keep it small or drop it; do not
raise it.

### Step length and cadence — the number that is wrong

**This is the measured fault.** Cadence and stride are locked to the speed by one line of arithmetic:

    steps per second = speed / step length
    cycle seconds    = 2 × step length / speed

Our rig's leg is **2.0 studs** from hip to sole (measured on `blender/r15_rig.py`, feet at z −2.05, hip at z 2.00). A
step cannot be longer than `2 × 2.0 × sin(hip swing)`: **2.00 studs at ±30°**, **2.83 studs at ±45°**. Past that the
knee is locked straight and the figure is skating.

At the owner's fixed speeds, with the longest step that still reads as a step:

| speed | longest honest step | steps/s | cycle | cycle at 30 fps |
| --- | --- | --- | --- | --- |
| walk **18** | 2.0 studs (±30°) | **9.0** | **0.222 s** | **6.7 frames** |
| sprint **26** | 2.4 studs (±37°) | **10.8** | **0.185 s** | **5.6 frames** |

**What cadence those speeds need: 9.0 steps/s at walk 18 and 10.8 steps/s at sprint 26**, i.e. a cycle of 0.222 s
and 0.185 s. No animation of 20 frames at 30 fps can show that cycle, so the cycle has to be **6 to 7 frames per
cycle at 30 fps**, or the character slides.

Our current cycle is 20 frames (0.667 s). At walk 18 it travels `18 × 0.667 = 12.0` studs per cycle while the two
steps cover `2 × 2.0 = 4.0` studs. **The other 8.0 studs, 67%, are a slide.** At sprint 26 the same cycle travels
17.3 studs against 4.8 studs of step: **72% slide**. The figure in `a-8865` and `b-8866` plants every step, which is
what the clip is selling.

The fix is to **tie the animation's playback speed to the real speed** (Roblox `Animator` speed) and choose the cycle
length so the feet match at **one** reference speed. Playback speed scales the cycle, so the stride stays the same
length in the world at both speeds and the slide goes to **0**:

| cycle at 18 studs/s | travel per cycle | longest step the leg reaches | skate | reads as |
| --- | --- | --- | --- | --- |
| **9 frames** (0.300 s) | 5.40 studs | 2.70 studs, inside the leg | **0%** | honest, and choppy at 30 fps |
| 13 frames (0.433 s) | 7.80 studs | 2.83, at the ±45° limit | **27%** | a long stride, some skate |
| 16 frames (0.533 s) | 9.60 studs | 2.83, at the ±45° limit | **41%** | the usual blocky rig cheat |
| 20 frames (0.667 s) | 12.00 studs | 2.00, what we ship | **67%** | what we ship now |

At sprint 26 the same 20-frame cycle travels 17.34 studs against the same 4.8 studs of step: **72% skate**.

**Read the table as a choice, not a wish:** only the 9-frame cycle is free of slide, because only it keeps the step
inside the leg's reach. A 9-frame cycle is 4 frames per step; it will look fast. If the owner prefers a calmer 16-frame
cycle, the price is a **41% skate**, and that price must be written down and accepted, not hidden. **Do not** ship a
20-frame cycle and call it a walk.

The 13-frame reference is the one number this section wants from a strip: the clip must confirm the step length. Ask:
`a-8865` from 1.7 s to 11.0 s at 30 fps, so I can count steps per second by counting footfalls.

### Ease in and ease out

The clip never shows a still pose between directions — the transitions are continuous, which is why the bullet says
"clean transitions". Our ease times stand: facing 0.18 s to 90%, angles 0.10 s, speed 0.14 s, sprint amount 0.20 s
(`docs/MOVE-POSE.md`).

At 30 fps, 0.18 s is **5.4 frames** and 0.10 s is **3 frames**. A turn that takes 5 frames in the game is the same
turn the clip shows between two of its directions. **[read ±2 frames]** at `a-8865` `f5`-`f8`, but the sheet's frames
are 0.86 s apart, so the frame count comes from the ease maths, not from the sheet. Confirm with the same strip.

### The walk and sprint table, 20 rows

**Read these three lines first. They are the three things the game does wrong now, and the number that fixes each.**

1. **The arms cross the chest.** The shoulder is written on **Z** (a roll across the body), not on X. A Z rotation is
   what folds the arms inward. **Fix: shoulder forward/back on X only, Z = 0, swing ±20° at the walk and ±28° at the
   sprint.**
2. **The body bends at the waist.** `blender/poses.py` carries `LowerTorso = 14°` plus `UpperTorso = 2°`, so the
   chest folds forward 16° on a walk. **Fix: one lean number, 3° at the walk and 8° at the sprint, and 0° of extra
   waist bend.**
3. **The knees swing inward.** Any Y or Z on the leg joints turns the knee toward the other leg. **Fix: hip and knee
   on X only, knee peak 64° at the walk and 78° at the sprint, the two shins parallel.**

This is the table to type into `Animator`: one row per frame of **one full stride**, both steps. Every number is in
degrees except the hip height, which is in studs. **The source is `a-8865-stride.png`**: 36 frames across 1.2 s at
30 fps, six across, one frame is 1/30 s. It replaces the 16-frame `a-8865` sheet for the walk.

**How the rows run.** Row 0 is the **left heel strike**. The right heel strikes on **row 10**, and row 19 leads back
into row 0, so the stride loops. **Rows 0-9: the left leg leads. Rows 10-19: the right leg leads.**

**How to play it.** The table is 20 frames at 30 fps = **0.667 s at Animator speed 1.00**. The cadence in the table
above needs **6.67 frames at walk 18** and **5.56 at sprint 26**, so the Animator speed is **3.00 at walk** and
**3.60 at sprint**. That is a real cost and it is in the limits row under the table.

**What each sign and axis means.** Every hip, knee, shoulder and elbow number is a rotation on **X only**: hip
positive is the thigh forward, knee positive is the shin folded back, shoulder positive is the arm forward, elbow
positive is the forearm straightened. **Any Y or Z on these joints is a fault**, not a small number. The left
shoulder carries the right shoulder's number with the sign flipped, so the arms alternate. Lean is one number, in
degrees off vertical, on the lower torso, with the chest and head at 0.

**The hip height** is the distance from the hip line to the planted sole, in studs, from the rig's own leg: two
0.97-stud bones, so `h = 0.97·cos(hip) + 0.97·cos(hip − knee)` on the straighter leg (the larger of the two).
Idle is 1.93, and every height below is that formula, not a read.

### The eight directions, on top of one stride

The clip does not hold eight separate poses: it turns one stride and keeps the steps. So the stride above is shared,
and each direction adds these five numbers to it.

| direction | yaw | bank | waist twist | shoulder Z | stride kept | tag |
| --- | --- | --- | --- | --- | --- | --- |
| forward | 0° | 0° | 0° | **0°** | 1.00 | yaw [read ±10°] at `a-8865` `f3` |
| forwardLeft | +45° | 4° | 6° | **0°** | 0.95 | yaw [read ±12°] at `f5`-`f8` |
| left | +90° | 8° | 10° | **0°** | 0.85 | yaw [read ±10°] at `f11`-`f12` |
| backLeft | +135° | 4° | 6° | **0°** | 0.80 | [est], midpoint |
| back | 180° | 0° | 0° | **0°** | 0.75 | yaw [read ±10°] at `f15`-`f16` |
| backRight | −135° | −4° | −6° | **0°** | 0.80 | [est], midpoint |
| right | −90° | −8° | −10° | **0°** | 0.85 | [read ±10°] at `f11`-`f12`, mirrored |
| forwardRight | −45° | −4° | −6° | **0°** | 0.95 | [read ±12°], mirrored |

These are the numbers `MovePose` holds after pass 22: yaw and stride as read above; bank 4° and waist twist 6° on
the forward and back diagonals, bank 8° and waist twist 10° on the strafes, and shoulder Z still 0° in every
direction. Pass 22 restored the diagonal and strafe bank and waist rows that baseline commit `3d9c0208` had zeroed
(the lean into turns); the clip's strafe still does not open the arms, and the speed lean stays travel pitch only.
The stride scale is what a diagonal keeps: `0.95` at 45°, `0.85` across, `0.75` at the back, so the feet do not
skate further than forward. `MovePose` also holds the direction lean rows (0 forward/diagonals, 2 strafes, -4
back, -3 back diagonals) and the computed turn bank (6 walk / 9 sprint, clamped 12, hip Z clamped 14).

### Walk 18: one stride, 20 rows, 30 fps

| row | lead | L hip X | L knee X | R hip X | R knee X | L shoulder X | R shoulder X | elbow X | hip h | lean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | L plant | +30 | 8 | −30 | 26 | −20 | +20 | 78 | 1.74 | 3 |
| 1 | L | +27 | 11 | −27 | 36 | −19 | +19 | 78 | 1.80 | 3 |
| 2 | L | +19 | 14 | −19 | 54 | −16 | +16 | 79 | 1.88 | 3 |
| 3 | L | +11 | 16 | −11 | 64 | −12 | +12 | 80 | 1.92 | 3 |
| 4 | L | +3 | 20 | −3 | 58 | −6 | +6 | 82 | 1.90 | 3 |
| 5 | L | +0 | 22 | +0 | 48 | 0 | 0 | 84 | 1.87 | 3 |
| 6 | L | −3 | 20 | +3 | 42 | +6 | −6 | 82 | 1.86 | 3 |
| 7 | L | −11 | 18 | +11 | 35 | +12 | −12 | 80 | 1.84 | 3 |
| 8 | L | −19 | 16 | +19 | 21 | +16 | −16 | 79 | 1.88 | 3 |
| 9 | L | −27 | 21 | +27 | 14 | +19 | −19 | 78 | 1.81 | 3 |
| **10** | **R plant** | **−30** | **26** | **+30** | **8** | **+20** | **−20** | **78** | **1.74** | **3** |
| 11 | R | −27 | 36 | +27 | 11 | +19 | −19 | 78 | 1.80 | 3 |
| 12 | R | −19 | 54 | +19 | 14 | +16 | −16 | 79 | 1.88 | 3 |
| 13 | R | −11 | 64 | +11 | 16 | +12 | −12 | 80 | 1.92 | 3 |
| 14 | R | −3 | 58 | +3 | 20 | +6 | −6 | 82 | 1.90 | 3 |
| 15 | R | +0 | 48 | +0 | 22 | 0 | 0 | 84 | 1.87 | 3 |
| 16 | R | +3 | 42 | −3 | 20 | −6 | +6 | 82 | 1.86 | 3 |
| 17 | R | +11 | 35 | −11 | 18 | −12 | +12 | 80 | 1.84 | 3 |
| 18 | R | +19 | 21 | −19 | 16 | −16 | +16 | 79 | 1.88 | 3 |
| 19 | R | +27 | 14 | −27 | 21 | −19 | +19 | 78 | 1.81 | 3 |

**What `a-8865-stride.png` settles, and what it does not.** The figure is seen from behind at about 40 × 70 px per
tile, so the reads are against the tile grid and the figure's own height:

| read | value | why | tag |
| --- | --- | --- | --- |
| the swing axis | **X, forward and back** | no frame shows a hand in front of the chest; both hands stay outboard of the torso the whole stride, which a Z roll cannot do | [read] |
| shoulder swing | **±20°** | the hands travel 6-8 px fore-aft, and a 1.0-stud arm moves 0.017 studs per degree | [read ±6°] |
| elbow bend | **84°**, 78-84 | forearms held forward, hands at hip height, all 36 frames | [read ±8°] |
| lean off vertical | **3°** | the hip-to-head line against the grout lines; 3-4° is the most any frame shows | [read ±3°] |
| knee plane | **X only, shins parallel** | no frame shows a shin angled toward the midline | [read] |
| knee peak | **64°** | the swing foot lifts 9-13 px, 0.6-0.9 studs | [read ±12°] |
| step split | **1.9-2.3 studs** | the feet are 28-34 px apart at the widest | [read ±0.4] |

That step split gives the hip's **30°** amplitude, `sin⁻¹(2.0 / 4.0) = 30°`. **The hip numbers themselves are
[est]** — the strip gives the split, not the angle of one thigh. **The rows are [est] between the reads:** 36 frames
hold about 5 strides, so one stride is 6-7 frames and the strip gives 6-7 real poses per step, not 20.

**Two columns are superseded by the 25 fps study.** `STUDY-movement-2026-12-13.md`, read from `walk-stride.png`
(30 frames at 25 fps, cropped and enlarged), puts the walk's elbow at **10-20°**, not the 78-84 above, and the
shoulder at **±18° walk / ±32° run**, not ±20 / ±28. The build tables in `plans/MOVEMENT-VFX-BUILD.md` carry those
numbers and that page is the build truth. The rows above stay as what this strip gave me.

### Sprint 26: one stride, 20 rows, 30 fps

The same rows, with the stride opened to the 2.4-stud step (**±37°**), the arm swing to **±28°**, and the lean to a
single **8°**. The chest and the head stay at 0: the head is level because nothing bends above the hips, not because
the head is counter-rotated.

| row | lead | L hip X | L knee X | R hip X | R knee X | L shoulder X | R shoulder X | elbow X | hip h | lean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | L plant | +37 | 12 | −37 | 55 | −28 | +28 | 86 | 1.65 | 8 |
| 1 | L | +33 | 16 | −33 | 66 | −27 | +27 | 86 | 1.74 | 8 |
| 2 | L | +24 | 20 | −24 | 78 | −23 | +23 | 87 | 1.85 | 8 |
| 3 | L | +13 | 22 | −13 | 73 | −16 | +16 | 88 | 1.90 | 8 |
| 4 | L | +4 | 26 | −4 | 63 | −9 | +9 | 90 | 1.87 | 8 |
| 5 | L | +0 | 28 | +0 | 53 | 0 | 0 | 92 | 1.83 | 8 |
| 6 | L | −4 | 27 | +4 | 48 | +9 | −9 | 90 | 1.80 | 8 |
| 7 | L | −13 | 25 | +13 | 40 | +16 | −16 | 88 | 1.81 | 8 |
| 8 | L | −24 | 24 | +24 | 26 | +23 | −23 | 87 | 1.86 | 8 |
| 9 | L | −33 | 40 | +33 | 18 | +27 | −27 | 86 | 1.75 | 8 |
| **10** | **R plant** | **−37** | **55** | **+37** | **12** | **+28** | **−28** | **86** | **1.65** | **8** |
| 11 | R | −33 | 66 | +33 | 16 | +27 | −27 | 86 | 1.74 | 8 |
| 12 | R | −24 | 78 | +24 | 20 | +23 | −23 | 87 | 1.85 | 8 |
| 13 | R | −13 | 73 | +13 | 22 | +16 | −16 | 88 | 1.90 | 8 |
| 14 | R | −4 | 63 | +4 | 26 | +9 | −9 | 90 | 1.87 | 8 |
| 15 | R | +0 | 53 | +0 | 28 | 0 | 0 | 92 | 1.83 | 8 |
| 16 | R | +4 | 48 | −4 | 27 | −9 | +9 | 90 | 1.80 | 8 |
| 17 | R | +13 | 40 | −13 | 25 | −16 | +16 | 88 | 1.81 | 8 |
| 18 | R | +24 | 26 | −24 | 24 | −23 | +23 | 87 | 1.86 | 8 |
| 19 | R | +33 | 18 | −33 | 40 | −27 | +27 | 86 | 1.75 | 8 |

**Tags:** the sprint's **8° lean is [est ±4°]**. The strip `a-8865-stride.png` is the run, not the sprint, and it
shows the torso within 3-4° of vertical; `b-8866` (a sprint start) was read at 16°. A steady sprint sits between the
two, and the owner's fault is a body that folds, so the build takes **8**, not 16. **The arm swing (±28°) and the
elbow (86-92°) are [est ±8°]** — the strip's walk amplitude scaled up, since the sprint needs the same path at
5.56 frames per stride instead of 6.67. **The hip amplitude (±37°) is [est]** from the 2.4-stud step; the knee peak
(**78°**) is [est], above the walk's 64° because the foot must clear at a lower hip. **The bob is 1.65 to 1.90,
0.25 studs**, twice the walk's — a consequence of the 74° leg split, and the number most likely to need a fix after
the sprint strip.

**Limits row, walk and sprint.** The strip **cannot show** the roll of the foot from heel strike to toe-off, the hip's
side-to-side sway, the wrist or forearm roll, whether the hands fist or open, or the shoulder's own Y (the arm's
twist). At 40 × 70 px the wrist is 2 px. It also cannot show **which rows survive 3× playback**: at Animator speed
3.00 the renderer shows about 7 of these 20 rows per cycle. **The one view that would settle the arm axis for
good** is a **front three-quarter** pass at 30 fps for one stride — from behind, a 15° Z roll and a 15° X swing look
nearly the same, and only a front or side view separates them. The one extra strip for the numbers is still
`a-8865` from 1.7 s to 11.0 s at 30 fps, full size, which holds about 9 strides and settles the hip amplitude to
±3°.

---

## 2. Sprint lean

### What the clip says in words [text]

`b-8866`, bullets on `f4`-`f15` (3.26-15.21 s):

- "Natural sprint mech[...]"
- "No backwards sprinting"
- "Slight forward lean at spr[int]"
- "Sprint start effect with foot dust part[icles]"
- "Dynamic body posture while sprintin[g]"
- "Realistic ground reaction effect"
- "Added Stamina Bar"

**The source calls its own lean "slight".** That is the single most useful line on the whole sheet. Our old table
leaned 20° in total (LowerTorso 14 + UpperTorso 6) and the owner's own words for it were "reads like a fall". A lean
his clip calls *slight* is not 20°.

### The angles

Read off `b-8866` `f5`-`f9` (4.35-8.69 s), where the figure is side-on, against the wall's vertical lines:

| part | angle off vertical | tag |
| --- | --- | --- |
| hips and lower torso | **12°** ±5 forward | [read ±5°] |
| chest, on top of the hips | **+4°** ±4 (16° total at the shoulders) | [read ±4°] |
| head and neck | **−8°** ±4, counter-rotated so the eye line is level | [read ±4°] |
| total at the shoulders | **16°** ±6 | [read ±6°] |

The head being counter-rotated is the difference between "sprint" and "fall". In `b-8866` `f6` (5.43 s) the figure is
leaning hard and the **head is up**. That is the pose the owner asked for in his words about our walk: "his lean is
real but the head sits over the hips".

**The clip's own maximum, at a sprint start** — read it, then read the next paragraph for the number the build takes:

| joint | walk 18 | sprint 26 |
| --- | --- | --- |
| `LowerTorso` forward | 2° | **12°** |
| `UpperTorso` forward | 0° | **+4°** |
| `Head` back | −2° | **−8°** |
| total | 2° | **16°** |

Our `MovePose` lean table has **8° at 26** and 0 at 18 (`docs/MOVE-POSE.md`). **The build is 8° short at the sprint
and it has never rendered anyway** — see the measured failure below.

**Which lean the build takes: 8°, not 16°.** The 16° is the clip's own maximum, read at a sprint *start*. The 30 fps
walk strip `a-8865-stride.png` shows a steady run within **3-4°** of vertical, and the owner's complaint is that the
body folds. So the table in section 1 carries **one number per row**: 3° at the walk, 8° at the sprint, with the chest
and head at 0. The head is level because nothing bends above the hips. The 12 / +4 / −8 split on this page stays as
the record of what `b-8866` shows at its fastest moment; it is not the number to type.

### Why the lean has never appeared

`docs/MOVE-POSE.md` records five routes measured on this rig in Play, BETA v423, in studs of head movement:

| route | written | head moved |
| --- | --- | --- |
| `AnimationConstraint.Transform` on `Waist` | 30° yaw every frame | **0.02** |
| `Motor6D` beside `Waist`, constraint off, world `C0/C1` | 30° yaw | **3.2° of 30°** |
| the same `Motor6D`, part-local `C0/C1` | 30° yaw | no move |
| the same, `Waist` destroyed first | 30° yaw | no move |
| `IKControl` `LowerTorso -> UpperTorso` | 30° yaw | **0.03** |
| `IKControl` `HumanoidRootPart -> LowerTorso` | 6° forward + 6° side | **0.019**, then **0.035** |

An **8°** lean of the upper body moves the head about **0.24 studs** on a 5-stud R15 (the waist sits near z 3.0, the
head near z 4.7, so `1.7 × sin 8° = 0.24`). The best route we have moves it **0.019**. So the lean is **under 8% of
what it must be**: it is not small, it is absent. The only route left is an uploaded animation on the `Animator`, written
to the same joints the clips use.

### Ease in and ease out

`b-8866` `f3`-`f4` (2.17-3.26 s) shows the start of a sprint with the dust effect. The lean is **not** a step: the
figure's torso angle changes across those two frames, about **1.1 s** apart. **[read ±1 frame]**.

The clip's own sprint start also shows **foot dust** at that moment ("Sprint start effect with foot dust particles")
and a **ground reaction effect**. Both are effects we do not have at all.

Target: lean in over **0.30 s** (9 frames at 30 fps) on a sprint start, out over **0.35 s**; dust for **0.25 s** at the
first stride. The 0.30 s comes from the clip's f3→f4 change; the 0.35 s out is our choice and is marked as such.

### Stamina bar

**A stamina bar exists** in the clip: a thin bar in the top strip of `b-8866`, visible on `f4` through `f15`. It is
not a HUD we have. **[read]** that it exists; **[strip]** for its drain rate — I cannot see the fill change across
1.09 s frames.

---

## 3. Foot IK from the stair clip

### What the clip shows [text]

`d-8868`, title "IK FOOT" over `f1`-`f5` (0.00-8.11 s). The figure climbs a white staircase, camera behind and
slightly above. The staircase is the only object; the floor is flat grey.

### What the fine sheet gives

`d-8868-stairs.png`, 18 stair frames across 0-9 s at **0.50 s apart**, six across:

| what | value | how it was read | tag |
| --- | --- | --- | --- |
| tread rise | **about 0.55 studs** | the tread is ~11 px tall against a figure ~95 px tall (5 studs) | [read ±0.15] |
| treads per step | **1** | one foot on the new tread while the other is still on the step below | [read] |
| raised thigh | **35-45° forward** | the thigh line against the riser edge | [read ±12°] |
| raised knee | **55-65°** | the ankle sits under the knee, the shin near vertical | [read ±12°] |
| hip drop on the plant | **under 0.15 studs** (2-3 px) | the hip line across two frames | [read ±0.08] |
| when the foot lifts, as a share of the step | — | 0.50 s spacing, a step under 0.30 s | **[strip]** |
| sole height at the plant | — | the sole is 3-4 px | **[strip]** |

**This changes one shipped constant.** The build (`docs/FOOT-IK.md`) steps a foot up **1.20 studs**. The clip's tread
is **about 0.55**, so the build is more than twice as generous: it will snap a foot onto a ledge the clip makes the
player walk up. The target is **0.60 studs** [read ±0.15], and the knee that goes with it is **55-65°**, not the 65°
the build uses at a 55° thigh. Accept both only after the 60 fps strip, which is still owed for the sole height and
the moment of the lift.

### What a 16-frame sheet *can* give

- The staircase is climbed in **at least 5 sheet frames** (0.00 to 8.11 s), so a flight takes **8 s or more**
  [read ±2 s]. It is not a sprint up the stairs.
- The figure's foot rises **about one tread per step**, not two: at `f3` (4.05 s) one foot is up on a tread and the
  other is still on the step below. **[read at the frame size only as a fact, not a length]**

### What it cannot give, and what I will do about it

These are the numbers the build needs. The **16-frame** sheet gives none of them; the **fine** sheet above gives two of
them and leaves four.

| number the build needs | why the 16-frame sheet fails | state |
| --- | --- | --- |
| tread rise (studs) | the treads are 3-4 px tall at sheet scale; the figure is 70 px | **read: ~0.55 [read ±0.15]** from the fine sheet |
| knee bend at the raised leg | 3-4 px of knee | **read: 55-65° [read ±12°]** from the fine sheet |
| hip drop when the foot plants | the hips move maybe 2 px against a 70 px figure | **read: under 0.15 studs [read ±0.08]** from the fine sheet |
| tread depth, and the nosing overhang | not visible at all from behind | **[strip]** |
| sole height at each step | needs the foot at the moment of plant, one frame before and after | **[strip]** |
| when the foot lifts (as a fraction of the step) | the whole step is shorter than the sheet's 2.03 s spacing | **[strip]** |

What I will **not** do is carry over the current numbers as if the clip confirmed them. The current build
(`docs/FOOT-IK.md`) holds:

| constant | value now | status after this sheet |
| --- | --- | --- |
| ray length | 6.0 studs | ours, unconfirmed |
| tolerance | 0.05 studs | ours, unconfirmed |
| step up | **1.20 studs** | **suspect: the fine sheet reads the tread at ~0.55, so 1.20 is about twice the clip** |
| step down | 0.80 studs | ours, unconfirmed |
| sole | 0.15 studs (measured from the foot part, 0.30 Y) | ours, measured on our rig, fine |
| weight fade | 0.12 s | ours, unconfirmed |

The one thing this sheet **does** establish about the design: the clip's character climbs with a **small** rise per
step and **many** steps, and the feet stay on the treads. If the real rise turns out to be 0.4-0.6 studs, our 1.20
step-up is more than twice as generous as the clip and will snap a foot up onto ledges the clip would make the player
walk up.

**Strip request:** `d-8868` from **0.0 s to 9.0 s at 60 fps**, full size. That is 540 frames; at 10 fps it is 90.
The fine sheet answers the tread rise and the knee; the strip is still the only way to place the sole and the lift
inside a step.

---

## 4. The swing

### The contract does not change

**20 frames at 30 fps, 0.667 s, contact on frame 7 (0.2333 s).** The owner has repeated this in his own words and
pass 166 tried 33 frames and was taken out in pass 167. This page does not reopen it.

### What has to fit in those 20 frames

Read from the live clip file (`PickaxeClip`: phases 4 / 3 / 5 / 8, keys 0 / 4 / 7 / 12 / 20), and expressed as
fractions of the clip's own timing so it can be checked against the source:

| phase | frames | seconds | share of the clip |
| --- | --- | --- | --- |
| wind-up start | 0 | 0.0000 | 0% |
| top of the back-swing (chamber) | **4** | **0.1333** | **20%** |
| **contact** | **7** | **0.2333** | **35%** |
| follow-through starts | **12** | **0.4000** | **60%** |
| return to idle | 20 | 0.6667 | 100% |

So, as fractions: **wind-up 20%, strike 15%, follow 25%, recover 40%**, with the hit at **35% of the clip**.

### What the source clip's own timing is

The seraph clip was measured earlier at **681 frames at 30 fps** with two swings: **1.03 s** and **0.83 s**
(`docs/CLIP-POSES.md`, from frames 405-452, 14.00-15.07 s). Against those, our 0.667 s clip runs at:

| against | source | ours | ratio |
| --- | --- | --- | --- |
| the long swing | 1.03 s | 0.667 s | **0.65×** (ours is 35% shorter) |
| the short swing | 0.83 s | 0.667 s | **0.80×** |

This sheet (`g-8860`, 16 frames at **1.51 s** spacing) cannot re-measure either swing: one swing is shorter than one
sheet step. It confirms only the order — a raised glow, then a burst at the ground, then the glow low and forward
(`f9`-`f13`, 12.11-16.65 s). **[read]**

### The one thing the sheet changes

The burst in `g-8860` sits **low and in front of the figure** on `f9`-`f12` (12.11-16.65 s) and the pick is **still
down** at `f13` (18.16 s). Our contact pose (measured last pass) puts the hand at **(−0.28, −0.66, +0.22)** — 0.66
studs forward, 0.22 above the hip line — which is low and forward. **The sheet agrees with the pose we solved.**
That is the first time a clip frame and one of our numbers have lined up, and it is worth saying plainly.

**Strip request:** `g-8860` from **10.0 s to 20.0 s at 60 fps**, full size, so the four phases of one swing can be
timed against 20 frames at 30 fps.

### The swing table, 20 rows, 30 fps, contact on row 7

**Row 7 is the hit**: 0.2333 s, 35% of the clip. Row 20 is row 0 again, so the table loops.

**What each column is.** Shoulder pitch positive is the arm forward; shoulder roll negative is the arm's line across
the body; elbow negative is the arm folded; wrist positive is the hand bent forward; torso twist positive is the chest
turned to the character's left. Hip height uses the walk's formula on both legs and takes the mean, because both feet
are down. **Pick head up** is studs above the planted sole; **pick head forward** is studs ahead of the hip line. The
head is the hand plus **1.65 studs** (half the 3.3-stud handle) along the blade's aim.

| row | shoulder pitch | shoulder roll | elbow | wrist | torso twist | hip h | pick head up | pick head fwd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 1.94 | +0.18 | −0.13 |
| 1 | +9 | 0 | −7 | −2 | 0 | 1.94 | +0.47 | −0.48 |
| 2 | +30 | 0 | −22 | −8 | 0 | 1.93 | +2.66 | −2.10 |
| 3 | +51 | 0 | −38 | −13 | 0 | 1.93 | +4.58 | −1.66 |
| **4** | **+60** | **0** | −45 | **−15** | **0** | **1.92** | **+4.93** | **−1.65** |
| 5 | +37 | −10 | −45 | −9 | +8 | 1.90 | +4.59 | −0.66 |
| 6 | −7 | −30 | −45 | +4 | +22 | 1.86 | +1.38 | +2.41 |
| **7** | **−30** | **−40** | −45 | **+10** | **+30** | **1.83** | **+0.64** | **+2.87** |
| 8 | −30 | −36 | −47 | +11 | +30 | 1.83 | +0.53 | +2.78 |
| 9 | −30 | −26 | −52 | +12 | +30 | 1.82 | +0.28 | +2.53 |
| 10 | −30 | −14 | −58 | +14 | +30 | 1.80 | −0.02 | +2.17 |
| 11 | −30 | −4 | −63 | +15 | +30 | 1.79 | −0.24 | +1.84 |
| **12** | **−30** | **0** | −65 | **+16** | **+30** | **1.78** | **−0.33** | **+1.70** |
| 13 | −29 | 0 | −62 | +15 | +29 | 1.79 | −0.31 | +1.62 |
| 14 | −25 | 0 | −55 | +14 | +25 | 1.83 | −0.26 | +1.42 |
| 15 | −21 | 0 | −44 | +11 | +21 | 1.86 | −0.19 | +1.13 |
| 16 | −15 | 0 | −33 | +8 | +15 | 1.90 | −0.10 | +0.79 |
| 17 | −9 | 0 | −21 | +5 | +9 | 1.92 | −0.01 | +0.46 |
| 18 | −5 | 0 | −10 | +2 | +5 | 1.94 | +0.09 | +0.16 |
| 19 | −1 | 0 | −3 | +1 | +1 | 1.94 | +0.16 | −0.05 |

**Tags on this table.** Rows **0, 4, 7, 12 and 20 are [text]**: they are the live clip's own keys
(`PickaxeClip.KEYS`, `blender/poses.py`), measured in Play on pass 158 and solved against the rig on pass 164. The
rows between are the clip's own smoothstep between those keys (the same function `sampleInto` runs), so they are
**[est] ±3°**. The **pick head** is **[read ±0.15 studs]** on rows 4, 7 and 12, where the blade was measured in Play
(ahead +0.34 / +1.43 / +1.00, up +2.55 / −0.82 / −1.38 from the root), and **[est] ±0.25** between them. The **hip
height** is the walk's **[est]** formula. PASS 292 re-solved the row 12 elbow from −90 to −65 so the R6 shoulder
plus elbow total is capped at −95; the elbow column in rows 8 to 19 is recomputed from that key and remains [est].

**Row 7, the row the build times to.** Shoulder −30 pitch and −40 roll, elbow folded 45°, wrist +10, chest turned
30°, hips **0.10 studs** below idle, and the pick head **0.64 studs above the sole, 2.87 studs ahead of the hip
line**. That is the one row a clip frame confirms: `g-8860` `f9`-`f12` shows the burst low and in front of the
figure, and the pick still down at `f13`.

**One thing this table exposes.** From row 12 to row 17 the pick head is **below the planted sole**, by 0.33 studs at
its lowest. Either the blade digs in — which the seam hit wants — or it clips through the floor on a swing at nothing.
That is the owner's call, not a number to change quietly.

**Limits row, swing.** The sheet **cannot show** the wrist rotation behind the body (the hand is hidden by the
shoulder at the chamber, rows 3-4), the depth of the pick toward or away from the camera, whether the grip slides
along the handle, or whether the left hand comes to the grip. The **one extra strip: `g-8860` from 10.0 s to 20.0 s
at 60 fps, full size** — about 600 frames, which is 50 samples inside the 0.83 s swing and enough to place the
chamber and the follow to ±1 frame.

---

## 5. Hit juice

### What the clip shows

`g-8860`, the seraph night clip:

| what I see | where | tag |
| --- | --- | --- |
| green and orange particles crossing the figure | `f5` (6.05 s) | [read] |
| a bright cyan and gold burst **low on the ground, in front of the figure** | `f9`-`f16` (12.11-22.70 s) | [read] |
| the burst covers roughly the **lower third** of a 1080-tall frame | `f11`-`f13` (15.13-18.16 s) | [read ±10%] |
| the glow is still there **three sheet frames later** (about 4.5 s) | `f9` to `f16` | [read] |

`d-8868`, the health system section, gives the **damage** side: a health bar top right on `f6`-`f11`, a red voxel, and
a **red vignette over the whole screen** at `f9` (16.21 s). **[read]**

### What the timing numbers are — and are not

The burst's flash duration, the spark count, the dust, the damage number's rise and fade, and the banner's slide and
hold **cannot be read from a 1.51 s frame spacing**. Each of them is shorter than one sheet step. Every one is
**[strip]**, and the request is the same strip as section 4, plus **18.0-22.7 s** for the banner.

### What we ship now, for the record

From `src/shared/PickaxeJuice.luau`:

| effect | value now | note |
| --- | --- | --- |
| flash | **0.18 s**, size **1.6** | not checked against a clip |
| chips | **5**, **0.35 s** | not checked against a clip |
| floating number | rise **2.4 studs**, life **0.7 s**, size 26 | not checked against a clip |
| rare banner | **2.2 s** | not checked against a clip |
| shake, light | amplitude 0.06, 0.10 s | not checked |
| shake, heavy | amplitude 0.16, 0.20 s | not checked |
| trail window | frames 0-12 of the clip | read from the clip |

The only thing the sheet tells us about our sizes: **the clip's burst is much larger than a 1.6-stud flash.** At the
figure's 5 studs, the lower third of the frame is about **4 to 6 studs** of burst — three times our flash size. That
is a **[read ±1 stud]** for height and a **[strip]** for the rest. Do not change 1.6 to 5 on the strength of a
thumbnail; wait for the strip.

---

## 6. Parkour

### What the clip shows [text]

`e-8870`, "ADVANCED R15 MOVEMENT SYSTEM". The section titles on the sheet, in order:

| section title | sheet frames | seconds |
| --- | --- | --- |
| "8+ UNIQUE INPUT ACTIONS" | `f1` | 0.00 |
| "SLIDE, SLIDE JUMP, WALL RUN, DASHING, BOOSTING, ROLL & MORE" | `f2`-`f4` | 1.39-4.16 |
| "FULL MOBILE & CONTROLLER SUPPORT" | `f5`-`f7` | 5.55-8.32 |
| "CUSTOM MOVEMENT PHYSICS" | `f8`-`f10` | 9.71-12.48 |
| "AFTERIMAGES" | `f11`-`f12` | 13.87-15.25 |
| "VAULTING" | `f13`-`f16` | 16.64-20.80 |

The motion visible in those frames: a slide along the ground with speed lines (`f2`-`f3`), a wall run with long blue
streaks (`f4`-`f6`), a boost, a dash with motion blur (`f10`), **two to three ghost copies of the figure** during the
afterimage section (`f11`-`f12`, 13.87-15.25 s) **[read: at least two ghosts]**, and a vault over a blue block that is
about **one figure wide and one figure tall** (`f14`-`f16`, 18.03-20.80 s) **[read ±0.5 figure]**.

### What cannot be read

Start pose, end pose, duration and distance for each move are **[strip]** for all six moves. A move lasts 0.2-1.1 s;
the sheet's step is 1.39 s. Nowhere on this sheet is a move caught twice.

### What we ship now, and the one comparison the sheet allows

| move | speed | time | cooldown | vs the clip |
| --- | --- | --- | --- | --- |
| slide | 30 | **0.85 s** | 0.35 s | [strip] |
| slide jump | lift 34 | - | - | [strip] |
| roll | 26 | **0.55 s** | 0.9 s | [strip], and we ship it **off** |
| vault | 24 | **0.45 s** | 0.6 s | [strip] |
| dash | 60 | **0.18 s** | 1.2 s | [strip] |
| wall run | min 22 | **1.1 s** | 0.5 s | [strip] |
| boost | top 36 | 2.5 s tank | - | [strip] |

Every one of those numbers is ours. None was measured against this clip, and this sheet cannot measure them. The
**afterimages** are the one thing here we have **no number and no code for at all** — 2 to 3 ghost copies, faded.

**Strip request:** `e-8870` from **0.0 s to 20.8 s at 60 fps** (or 10 fps to keep it small), full size.

---

## 7. Landing tiers, the health flash, and the tier ladder

### Landing, from `d-8868`

[text] on `f14`-`f16` (26.35-30.40 s):

- "Small, medium, and heavy landing animations"
- "Fall damage system depending on fall distance"
- "Impact effects when hitting the ground"

So the clip confirms **three tiers**, and that the tier is set by **distance fallen**, not by speed. Our module sets
the tiers by **speed down** (`docs/LANDING.md`): under 50, 50-86, 87 and over. The two agree in practice — speed and
fall height are related by `v = sqrt(2 g h)` — but the clip's words are distance, so the spec records distance too:

| tier | speed down (ours, measured) | fall height at g = 196.2 |
| --- | --- | --- |
| small | under 50 | under **6.4 studs** (a normal 50-power jump) |
| medium | 50 to 86 | 6.4 to **19.1 studs** |
| heavy | 87 and over | **19.1 studs** and up |

Those heights are arithmetic on the place's own gravity, not a read: `50² / (2 × 196.2) = 6.4` and
`sqrt(2 × 196.2 × 19.1) = 86.6`. Tag: **derived**, and the constants are in `docs/LANDING.md`.

The clip's **settle times, crouch and camera dip** are [strip]: a landing is 0.1-0.5 s and the sheet step is 2.03 s.

### The health flash, from `d-8868`

- A health bar is on screen at `f6`-`f11` (10.13-22.29 s). **[read]**
- A red vignette covers the whole screen at `f9` (16.21 s). **[read]**
- It is **gone** by `f11` (20.27 s), which is 4.06 s later. So the flash is **shorter than 4.06 s** and nothing finer
  can be said. **[read ±2 s]**

**This is a real gap between the clip and us.** The clip's damage flash is a **full-screen red vignette**. Ours is a
**colour change on the health bar only** — `docs/LANDING.md` says plainly "no overlay, no second bar, no full screen
tint". The owner's clip shows the tint. The build chose not to. That decision needs to go.

Our timing for the record: fade **0.45 s**, weakest pulse 0.35, colour 255, 60, 54. Not checked against the clip.

### The tier ladder, from `h-8858` [text]

The guide's pickaxes, on sheet frames `f6`-`f9` (8.67-13.87 s), read straight off the screen:

| sheet frame | seconds | name on screen | price on screen |
| --- | --- | --- | --- |
| `f6` | 8.67 | **Bronze Pickaxe** | **315** |
| `f7` | 10.40 | **Iron Pickaxe** | **750** |
| `f8` | 12.13 | **Platinum Pickaxe** | **3,500** |
| `f9` | 13.87 | **Titanium Pickaxe** | **22,500** |
| `f9` (right panel) | 13.87 | **Uranium Pickaxe** | **37,500** |

Also read: **"Volcanic Pick"** in the forge shot (`f4`, 5.20 s), **"Basalt"** as an ore (`f10`, 15.60 s), a **sell**
screen (`f11`, 17.33 s), and a toast **"You got a new pickaxe! [Arcane Pickaxe]"** at `f15` (24.27 s).

**The ladder we ship is not this ladder.** Side by side:

| guide (clip) | price | we ship | price | match |
| --- | --- | --- | --- | --- |
| Bronze Pickaxe | 315 | Wood Pickaxe | 0 | no |
| — | — | Stone Pickaxe | 250 | no |
| — | — | Copper Pickaxe | 650 | no |
| Iron Pickaxe | 750 | Iron Pickaxe | 1,600 | **name only**, price 2.13× |
| — | — | Gold Pickaxe | 3,800 | no |
| Platinum Pickaxe | 3,500 | Crystal Pickaxe | 9,000 | no |
| Titanium Pickaxe | 22,500 | Obsidian Pickaxe | 21,000 | no |
| Uranium Pickaxe | 37,500 | Uranium Pickaxe | 48,000 | **name only**, price 1.28× |

Five names on screen, eight rows in our file, **two names shared and no price shared**. The guide's curve is roughly
×2.4, ×4.7, ×6.4, ×1.7 between its five visible rungs; ours is a flat ×2.4 to ×2.7.

**Stripping request:** `h-8858` from **8.0 s to 15.0 s** at full size, one frame per second, so the small print under
each price can be read. The **Shard and Glimmer cost per tier is not on this sheet at all** — the frames show a single
price per pick. **Not measurable — needs a live read or a closer frame.** Same for the **swing speed per tier**: the
guide does not show a swing on this sheet, and no tier is shown swinging twice.

---

## What we got wrong

Three lines. This is the part to read first.

1. **The body folds, and the arms fold with it.** The 30 fps strip `a-8865-stride.png` shows a run that stays within
   **3-4°** of upright and keeps both hands at the sides of the torso. We built a **14° waist bend plus a 2° chest
   bend**, and opened the shoulders **4-12° on Z** — the axis that pulls an arm across the chest. So the game bends
   where the clip stands up, and rolls the arms where the clip swings them. Two numbers fix it: **lean 3° (walk) /
   8° (sprint)**, and **shoulder Z = 0** with the swing on X.

2. **The feet slide, by two thirds of every step.** Cadence is not tied to speed. Walk 18 on a 20-frame cycle travels
   **12.0 studs**; two steps at 2.0 studs cover **4.0**. The remaining **8.0 studs, 67%**, is a skate — 72% at sprint
   26. The clip plants every step because its cadence follows its speed. This is the largest single visual fault in
   the movement, and no amount of lean will hide it.

3. **Our numbers belong to other games.** The guide's ladder is **Bronze, Iron, Platinum, Titanium, Uranium at 315,
   750, 3,500, 22,500, 37,500**; ours is eight rows named Wood through Uranium at 0 through 48,000, with two names
   shared and no price shared. The seraph swing is **1.03 s** in the clip and **0.667 s** here. The damage flash is a
   **full-screen red vignette** in `d-8868` `f9` and a **bar colour change** in our code. Three different clips, the
   same fault: we wrote a plausible number instead of reading the one on screen.

---

## What is still owed, and what is pending

| item | state |
| --- | --- |
| `c-8867` (20.8 s) | **not received.** No number from it is on this page. |
| `f-8871-qte` (23.6 s) | **not received.** The QTE showcase has no section yet; item 5 (hit juice) will take its timing from it. |
| item 3 (foot IK) | **half done.** Tread rise, knee and hip drop are read from the fine sheet; the sole height and the moment of the foot lift are still owed. |
| strips | the six requests below. Nothing in items 4 to 7 can be finished without them. |

## The strips I need, and why

| # | clip | seconds | rate | what it unlocks |
| --- | --- | --- | --- | --- |
| 1 | `a-8865` | 1.7-11.0 | 30 fps | step length and steps per second: the cadence and the slide fix (item 1) |
| 2 | `b-8866` | 3.0-9.0 | 60 fps | the lean angles and the lean-in time (item 2) |
| 3 | `d-8868` | 0.0-9.0 | 60 fps | tread depth, sole height at the plant, and when the foot lifts (item 3: the rise, the knee and the hip drop are now read) |
| 4 | `g-8860` | 10.0-20.0 | 60 fps | the four swing phases, the flash, the sparks, the dust, the damage number (items 4 and 5) |
| 5 | `e-8870` | 0.0-20.8 | 10-60 fps | start pose, end pose, duration and distance for all six parkour moves, and the afterimages (item 6) |
| 6 | `h-8858` | 8.0-15.0 | 1 fps | the small print under each price, to look for Shard and Glimmer costs per tier (item 7) |

A full-size strip of a phone recording is the only way to read these. **Do not** build item 5 from this page's
numbers alone: that section has no measured value in it, on purpose. Item 3 has the tread, the knee and the hip
drop, and nothing else.

## Where the two tables are, and how many rows

| table | place | rows | tag base |
| --- | --- | --- | --- |
| the eight directions | section 1 | 8 | yaw [read ±10°], the rest [text] |
| **walk 18, one stride** | section 1 | **20** | axis, amplitude, lean and knee [read] from `a-8865-stride.png`; the rows between [est] |
| **sprint 26, one stride** | section 1 | **20** | lean and arm swing [est ±4-8°] |
| **the swing, 30 fps, contact row 7** | section 4 | **20** | keys 0/4/7/12/20 [text], between them [est] |
