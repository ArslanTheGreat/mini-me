# RUN-CYCLE — his run and his sprint, one row per frame

**Status: nothing on this page is measured yet.** His mp4s are not in this repo and are not on this disk, so the
strips below are a request, not a result. **No number here is guessed.** Where a value is already known it says where
it came from; where it is not, the cell is empty and the page names the frame that will fill it.

The owner's decision: the run and the sprint are no longer a script tweak. They become a Blender animation that we
author, and Blender builds exactly what this page says. A wrong amplitude is worse than none, so a cell stays empty
until a frame shows it.

## 1. The frames I need cut

| # | clip | seconds | frames at 25 fps | frames at 30 fps | why this window |
| --- | --- | --- | --- | --- | --- |
| R | `8865.mp4` (the 8-direction run) | **2.80-4.80** | **50** (71-120) | 60 | the STUDY's own window starts at 2.80, so the run strip lines up with the walk study frame for frame; 2.0 s holds 2-3 of his strides, enough to pick the cleanest one |
| S | `8866 (3).mp4` (the sprint) | **4.30-5.80** | **38** (108-145) | 45 | inside 4.35-8.69 s, where the lean and the foot dust are both visible; 1.5 s holds 2-3 sprints |
| R2 (side) | either clip, **if a side-on pass exists** | any 1.5 s | 38 | 45 | see section 2: without a side view the stride and the reach cannot be separated from the camera |

**Cut at the file's own rate, and send the frames, not a sheet.** PNG or PGM, full size, numbered `f001.png` upwards.
If the file is 30 fps, send all 60 of R and all 45 of S — do not resample to 25, because a resampled frame is an
invented frame. Tell me the rate and the first frame's time, and I will set every `t` on this page from that.

**Name them** `run/` and `sprint/` under `captures/ref/`, so the strip and the numbers stay together.

## 2. The one thing that decides the stride: a side view

Every clip we have is shot from **behind and slightly above**. From behind, a foot that reaches 2.0 studs forward and
a foot that reaches 1.2 studs forward can project to the same pixels, because the reach is mostly along the camera's
own axis. So:

- **knee lift, hand travel, hip rise and fall** can be read from behind: they are almost all in the picture plane.
- **stride length and front-foot reach** cannot. They need a side view, or the clip's own floor grid with a known
  tile pitch, or a known camera distance.

If no side view exists, I will build the stride from the ground contact of the two feet in the behind view plus the
measured leg's 2.0 studs, and the page will say `[read ±]` with that reason on every stride cell. **Tell me if a side
pass exists before you cut anything else** — it is worth more than the other two strips.

## 3. How a strip becomes studs and degrees

**The scale.** The figure is **5.0 studs** tall (the same body every number in `docs/BLENDER-KNOWLEDGE.md` solves
against). Measure the figure's height in pixels on the frame, `H`, and the scale is **5.0 / H studs per pixel**. Read
`H` on the same frame as the measure: the camera's perspective changes the scale from the top of the frame to the
bottom, and a foot near the bottom edge is not on the head's scale.

**Angles.** Three points: the joint, and the two bones either side. A shoulder angle is the line from the shoulder
pivot to the elbow against straight down; an elbow angle is the line from the elbow to the wrist against the
shoulder-to-elbow line. Put the point on the joint's centre, not its edge. At 5 studs and 90 px of figure, **1 px is
about 3.2°** at a 2-stud bone, so a 2 px placement error is ±6°. That is the `[read ±]` on every angle below.

**Pair the limbs.** A run is symmetric: the left leg's frame 3 is the right leg's frame 3 + half a stride. When a
pixel is ambiguous on one side, the other side's frame settles it. That is why the strip must hold two clear strides.

**Say what is a number and what is a shape.** "The knee comes up high" is not a number. "The swing foot's sole is
1.15 studs above the floor at frame 9, ±0.2" is.

## 4. The eleven measures, defined

| measure | unit | how it is read on the frame | what it feeds |
| --- | --- | --- | --- |
| swing knee lift | studs | sole of the swing foot, above the floor line under it | the knee peak in the pose table |
| front foot reach | studs | the landing toe, ahead of the hip line | the stride and the plant frame |
| stride length | studs | the two feet's ground marks, one landing to the next landing of the same foot | the cadence and the playback rate |
| hand travel forward | studs | the hand's centre, ahead of the hip line, at its furthest forward | the shoulder's forward angle |
| hand travel back | studs | the same behind the hip line | the shoulder's back angle |
| elbow at the front | degrees | the angle at the front of the swing | the elbow curve |
| elbow at the back | degrees | the angle at the back of the swing | the elbow curve |
| shoulder at the front | degrees | the upper arm off vertical, forward | table column |
| shoulder at the back | degrees | the upper arm off vertical, behind | table column |
| torso lean | degrees | hip centre to neck, off vertical | the lean number |
| hip rise and fall | studs | the hip line's highest and lowest point of the stride | the pelvis bob in Blender |

## 5. The three beat marks

| beat | what it looks like | how to find it | goes in |
| --- | --- | --- | --- |
| **front foot lands** | the toe touches and the foot stops sliding; the knee is at its straightest | the first frame where the sole meets the floor line and does not move on the next frame | the row and its time, both legs |
| **back foot leaves** | the toe is the last thing down, the heel already up | the last frame the toe touches; the next frame it is clear | the row and its time, both legs |
| **lowest hip** | the hip line is at its lowest; the body is compressed and the next frames rise | the frame before the hip line starts to climb, read off the same hip landmark every frame | the row and its time |

Those three are what makes a run read as a run, and they are the only cells the Blender pass needs before it can
start blocking out the cycle.

## 6. Table 1 — the run, one row per frame

50 rows at 25 fps, 2.80-4.80 s. Times assume frame 1 is 2.80 s; I will reset them when you tell me the file's rate and
offset. **Every measure cell is empty on purpose.** When the strip arrives, one row per frame is filled, the three
beats are marked, and the stride is cut to the frames between two landings of the same foot.

| frame | t (s) | knee lift | front reach | stride | hand fwd | hand back | elbow front | elbow back | shoulder front | shoulder back | lean | hip rise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.00 | | | | | | | | | | | |
| 2 | 0.04 | | | | | | | | | | | |
| 3 | 0.08 | | | | | | | | | | | |
| 4 | 0.12 | | | | | | | | | | | |
| 5 | 0.16 | | | | | | | | | | | |
| 6 | 0.20 | | | | | | | | | | | |
| 7 | 0.24 | | | | | | | | | | | |
| 8 | 0.28 | | | | | | | | | | | |
| 9 | 0.32 | | | | | | | | | | | |
| 10 | 0.36 | | | | | | | | | | | |
| 11 | 0.40 | | | | | | | | | | | |
| 12 | 0.44 | | | | | | | | | | | |
| 13 | 0.48 | | | | | | | | | | | |
| 14 | 0.52 | | | | | | | | | | | |
| 15 | 0.56 | | | | | | | | | | | |
| 16 | 0.60 | | | | | | | | | | | |
| 17 | 0.64 | | | | | | | | | | | |
| 18 | 0.68 | | | | | | | | | | | |
| 19 | 0.72 | | | | | | | | | | | |
| 20 | 0.76 | | | | | | | | | | | |
| 21 | 0.80 | | | | | | | | | | | |
| 22 | 0.84 | | | | | | | | | | | |
| 23 | 0.88 | | | | | | | | | | | |
| 24 | 0.92 | | | | | | | | | | | |
| 25 | 0.96 | | | | | | | | | | | |
| 26 | 1.00 | | | | | | | | | | | |
| 27 | 1.04 | | | | | | | | | | | |
| 28 | 1.08 | | | | | | | | | | | |
| 29 | 1.12 | | | | | | | | | | | |
| 30 | 1.16 | | | | | | | | | | | |
| 31 | 1.20 | | | | | | | | | | | |
| 32 | 1.24 | | | | | | | | | | | |
| 33 | 1.28 | | | | | | | | | | | |
| 34 | 1.32 | | | | | | | | | | | |
| 35 | 1.36 | | | | | | | | | | | |
| 36 | 1.40 | | | | | | | | | | | |
| 37 | 1.44 | | | | | | | | | | | |
| 38 | 1.48 | | | | | | | | | | | |
| 39 | 1.52 | | | | | | | | | | | |
| 40 | 1.56 | | | | | | | | | | | |
| 41 | 1.60 | | | | | | | | | | | |
| 42 | 1.64 | | | | | | | | | | | |
| 43 | 1.68 | | | | | | | | | | | |
| 44 | 1.72 | | | | | | | | | | | |
| 45 | 1.76 | | | | | | | | | | | |
| 46 | 1.80 | | | | | | | | | | | |
| 47 | 1.84 | | | | | | | | | | | |
| 48 | 1.88 | | | | | | | | | | | |
| 49 | 1.92 | | | | | | | | | | | |
| 50 | 1.96 | | | | | | | | | | | |

## 7. Table 2 — the sprint, one row per frame

38 rows at 25 fps, 4.30-5.80 s. Same columns, same empty cells, same rule.

| frame | t (s) | knee lift | front reach | stride | hand fwd | hand back | elbow front | elbow back | shoulder front | shoulder back | lean | hip rise |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.00 | | | | | | | | | | | |
| 2 | 0.04 | | | | | | | | | | | |
| 3 | 0.08 | | | | | | | | | | | |
| 4 | 0.12 | | | | | | | | | | | |
| 5 | 0.16 | | | | | | | | | | | |
| 6 | 0.20 | | | | | | | | | | | |
| 7 | 0.24 | | | | | | | | | | | |
| 8 | 0.28 | | | | | | | | | | | |
| 9 | 0.32 | | | | | | | | | | | |
| 10 | 0.36 | | | | | | | | | | | |
| 11 | 0.40 | | | | | | | | | | | |
| 12 | 0.44 | | | | | | | | | | | |
| 13 | 0.48 | | | | | | | | | | | |
| 14 | 0.52 | | | | | | | | | | | |
| 15 | 0.56 | | | | | | | | | | | |
| 16 | 0.60 | | | | | | | | | | | |
| 17 | 0.64 | | | | | | | | | | | |
| 18 | 0.68 | | | | | | | | | | | |
| 19 | 0.72 | | | | | | | | | | | |
| 20 | 0.76 | | | | | | | | | | | |
| 21 | 0.80 | | | | | | | | | | | |
| 22 | 0.84 | | | | | | | | | | | |
| 23 | 0.88 | | | | | | | | | | | |
| 24 | 0.92 | | | | | | | | | | | |
| 25 | 0.96 | | | | | | | | | | | |
| 26 | 1.00 | | | | | | | | | | | |
| 27 | 1.04 | | | | | | | | | | | |
| 28 | 1.08 | | | | | | | | | | | |
| 29 | 1.12 | | | | | | | | | | | |
| 30 | 1.16 | | | | | | | | | | | |
| 31 | 1.20 | | | | | | | | | | | |
| 32 | 1.24 | | | | | | | | | | | |
| 33 | 1.28 | | | | | | | | | | | |
| 34 | 1.32 | | | | | | | | | | | |
| 35 | 1.36 | | | | | | | | | | | |
| 36 | 1.40 | | | | | | | | | | | |
| 37 | 1.44 | | | | | | | | | | | |
| 38 | 1.48 | | | | | | | | | | | |

## 8. The five "more pronounced" slots

Five places where his run is bigger than ours. **Two are known today and three wait on the strip** — the number in the
last column is the threshold the strip has to beat for the change to be real.

| # | what | our number today | his number | where it comes from | state |
| --- | --- | --- | --- | --- | --- |
| 1 | **swing knee lift** | **0.72 studs** (foot at the peak, table A2 row 13: hip 1.92, leg folded 64°) | empty | run strip R, the swing sole against the floor | **waiting** — the strip must beat 0.72 for the lift to change |
| 2 | **stride length** | **2.4 studs per step** (the authored table) and **2.65** in the shipped clip (5.30 per loop ÷ 2) | empty | run strip R, two landings of the same foot | **waiting**, and needs section 2's side view |
| 3 | **arm swing** | **±32°** on X | **±32°** | `STUDY-movement-2026-12-13.md`, the 25 fps close-up: "about 32 degrees either way" | **settled: no gap** — his arms are not bigger than ours |
| 4 | **torso lean** | **8°** | **8-12°** | the same study: "8 to 12 degrees" at a run | **half settled** — the gap is at most 4°, and the top of his range is 12 |
| 5 | **hip travel up and down** | **0.25 studs** (1.65 to 1.90, table A2) | empty | run strip R, the hip line frame by frame | **waiting** |

**Read slot 3 plainly: the arms are not the "more pronounced" part.** Ours already swing ±32° on the correct axis,
against his ±32°. If the game's run still looks flat, the cause is not the arm angle and it is not the axis — it is
either that the authored table is **not played at all** (section 9), or that the legs and the hips are too small.

## 9. What our run is today, and what each slot would change

Two different things are called "our run" in this repo, and only one of them is on screen.

| what | the number | on screen? |
| --- | --- | --- |
| the shipped run | Roblox's Ninja run, id `656118852`, **0.625 s loop, 5.30 studs** per loop, played at rate **3.07** for 26 studs/s (`LocomotionSet`) | **yes** — this is what the owner sees |
| the authored run | the 20-row sprint table in `plans/MOVEMENT-VFX-BUILD.md` A2: step 2.4, cycle 5.56 frames at 30 fps, played at rate **3.60** | **no** — nothing plays it; it is a target table |

So the refactor is not only "make the numbers bigger". It is **replace the Ninja loop with our own clip, then make
that clip bigger than the Ninja one.** Per slot:

1. **Knee lift 0.72 → his number.** The 20-row table sets it with the knee peak at 64° (row 13). The sole's height
   is `1.92 − [0.95 + 0.97·cos(11 + knee)]`, so at that hip a lift of **1.0** studs needs about **80°** of knee and
   **1.2** needs about **93°**. The change is the knee curve, not the hip's amplitude.
2. **Stride 2.4 → his number.** Per step, `step = 2 × 2.0 × sin(hip)`, so a 2.8-stud step needs **±44.4°** of hip —
   inside the leg's 45° limit, and the last honest step before the knee locks. Past that the figure skates.
3. **Arm ±32 → no change.** Keep the axis and the sign; do not inflate it to look "more".
4. **Lean 8 → up to 12.** The lean is carried by the uploaded clip (this rig cannot be tilted by script), so a 12° lean
   is a Blender change, not a `MovePose` change. Do not pass 12: the owner has already called 20° "a fall".
5. **Hip travel 0.25 → his number.** The bob follows the knee curve and the step: a longer step with a straighter
   stance knee gives a deeper bob. If his number is under 0.25, the table's contact knees (12/55) are too bent.

## 10. What the strips still cannot show

- **depth**, from behind: the stride and the reach, until a side view exists.
- **the foot roll** from heel strike to toe-off: the sole is 3-4 px at this size.
- **the grip and the wrist**, at 2 px.
- **the exact landing instant** on a soft landing: the toe meets the floor over 1-2 frames, so the beat is `[read ±1 frame]`.
- **whether his run is one stride or a loop with a blend**: the strip catches the move, not the clip's own cut.

Every one of these stays `[read ±]` with the reason written beside it. A cell with no reason is a cell I have not
finished.
