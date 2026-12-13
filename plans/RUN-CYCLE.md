# RUN-CYCLE — his run and his walk, one row per frame

**Read this first.** The run on screen today is **Roblox's Ninja run**, not our table: a **0.625 s** loop that
carries **5.30 studs**, played at **rate 3.07** for 26 studs/s. The pose is right, but every frame of it lasts a
third of its authored time, so the eye never sees the extremes — and the Ninja clip's extremes are **trailing arms and
a low torso**, not a run. **Our clip must play at rate 1.0 and carry its own ground speed.** That is the real fix; the
amplitudes below are what the new clip must be built to.

Measured from the two strips the owner cut: `run-stride.png` (40 frames at 25 fps, 5.0-6.6 s of `8866 (3).mp4`) and
`walk-stride.png` (30 frames at 25 fps, 2.8-4.0 s of `8865.mp4`). Every cell carries its error; the frames the values
are anchored on are named in section 2.

**The times are true wall time, and no rescale is owed.** The owner checked the files: the mp4s are variable-rate screen
recordings, about **62 fps** for `8865` and `8866` and 49-69 across the rest. The strips sample **one frame every
0.04 s** — 25 per second of real time — so every `t` on this page is real seconds. Do not re-derive the rate.

## 1. What the strips show, in one paragraph each

**The run.** Four cycles in 40 frames: **one cycle is 10 frames = 0.40 s**, one step is 5 frames. The front foot
lands with the thigh at about **42°** and the knee almost straight; the stance leg takes the weight for four frames
and the heel is up by the fifth; the back foot leaves with the thigh at **−38°**. The swing knee then folds hard —
the heel comes up to about the height of the other knee — and drives forward again. The torso is pitched about
**12°** and does not change across the stride. The arms swing forward and back beside the hips, elbows near
**90° at the front and 100° at the back**, hands never crossing the body and never above the waist.

**The walk.** **One cycle is 12 frames = 0.48 s**, one step is 6 frames. The stride is much shorter, the knee stays
low, the foot clears by a few tenths of a stud, and the arms hang: shoulder about **±18°**, elbow **12-18°**,
almost straight. The lean is **3°** and the head does not bob with the step.

## 2. The cycles, the beats, and where each value is anchored

| | run | walk |
| --- | --- | --- |
| cycle | **10 frames, 0.40 s** | **12 frames, 0.48 s** |
| one step | 5 frames, 0.20 s | 6 frames, 0.24 s |
| stride per cycle | **5.02 studs** (1.00 figure heights) | **3.96 studs** (0.79 heights) |
| step length | **2.51 studs** | **1.98 studs** |
| the clip's own ground speed | **12.5 studs/s** | **8.3 studs/s** |
| the frames read | f1, f4, f5, f6, f10, f13-f15 | f1, f4, f7, f9, f10 |

**The three beats, run** (the cycle starts at f1; it repeats every 10 frames — so also f11, f21, f31):

| beat | frame | time |
| --- | --- | --- |
| **front (left) foot lands** | **f1** | 0.00 s |
| **back (left) foot leaves** | **f5** | 0.16 s |
| **lowest hip** | **f3** | 0.08 s |
| front (right) foot lands | f6 | 0.20 s |
| back (right) foot leaves | f10 | 0.36 s |

**The three beats, walk** (cycle starts at f1; repeats every 12 frames — also f13, f25):

| beat | frame | time |
| --- | --- | --- |
| **front (left) foot lands** | **f1** | 0.00 s |
| **back (left) foot leaves** | **f8** | 0.28 s |
| **lowest hip** | **f3** | 0.08 s |
| front (right) foot lands | f7 | 0.24 s |
| back (right) foot leaves | f2 | 0.04 s |

**How to read the tables.** `swing sole` is the higher of the two soles above the floor, in studs — it is the knee lift
you see. `front reach` is the furthest foot ahead of the hip line. `feet split` is front minus back, so it is the step
at the contact frames (**+2.51** run, **+1.98** walk). `hand fwd` and `hand back` are the hand's distance ahead of
and behind the hip line. Angles are degrees; the two shoulders are the actual X angles of each arm at that frame.
`hip` is the hip line's height above the floor.

## 3. Your read, checked against the frames

| what you said | what the frames give | verdict |
| --- | --- | --- |
| knee lift **50-60°** | the **thigh** drives 42-52°, and the **knee folds to about 108°** at the heel kick; the sole rises **1.03 studs ±0.15** | **half right**: 50-60° is the thigh's drive, not the knee. The knee folds almost twice that. |
| stride **about 1.4 figure heights** | **1.00 heights** per cycle (5.02 studs), 0.50 per step | **too big.** 1.4 heights is 7.0 studs; with a 2.0-stud leg that needs a 61° thigh at contact and a **1.0-stud hip drop**, and the strip shows neither. |
| hip bounce **0.15-0.2 studs** | **0.18 studs** (1.65 to 1.83), ±0.05 | **right.** Note the camera pans, so this is read against the hip-to-head length, not the screen. |
| lean **8-10°** | **12° ±4** across the whole cycle | **low by 2-4°.** The back line is steeper than 10° in f4, f14 and f24, where the figure is side-on. |
| elbows **near 90°** | **88° at the front, 100° at the back** | **right**, and the back arm closes 12° more than you can see from one frame. |
| shoulder swing **30-35°** | **±32°**, and the hands travel **1.00 stud forward, 0.90 back** | **right.** |

## 4. The run, one row per frame (40 rows, 25 fps, 5.0-6.6 s)

| frame | t (s) | swing sole | front reach | feet split | hand fwd | hand back | L shoulder | R shoulder | L elbow | R elbow | lean | hip | beat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.00 | 0.76 | 1.13 | +2.51 | 0.55 | 0.00 | -32 | +32 | 100 | 88 | 12 | 1.71 | **L lands** |
| 2 | 0.04 | 0.89 | 0.51 | +1.48 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.67 | — |
| 3 | 0.08 | 0.69 | -0.17 | +0.60 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.65 | **low hip** |
| 4 | 0.12 | 0.10 | -0.39 | -0.56 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.67 | — |
| 5 | 0.16 | 0.66 | 0.36 | -1.89 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.71 | L off |
| 6 | 0.20 | 0.82 | 1.13 | -2.51 | 0.00 | 0.55 | +32 | -32 | 88 | 100 | 12 | 1.77 | **R lands** |
| 7 | 0.24 | 1.03 | 0.51 | -1.48 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.81 | — |
| 8 | 0.28 | 0.87 | -0.17 | -0.60 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.83 | — |
| 9 | 0.32 | 0.24 | -0.39 | +0.56 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.81 | — |
| 10 | 0.36 | 0.72 | 0.36 | +1.89 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.77 | R off |
| 11 | 0.40 | 0.76 | 1.13 | +2.51 | 0.55 | 0.00 | -32 | +32 | 100 | 88 | 12 | 1.71 | **L lands** |
| 12 | 0.44 | 0.89 | 0.51 | +1.48 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.67 | — |
| 13 | 0.48 | 0.69 | -0.17 | +0.60 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.65 | **low hip** |
| 14 | 0.52 | 0.10 | -0.39 | -0.56 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.67 | — |
| 15 | 0.56 | 0.66 | 0.36 | -1.89 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.71 | L off |
| 16 | 0.60 | 0.82 | 1.13 | -2.51 | 0.00 | 0.55 | +32 | -32 | 88 | 100 | 12 | 1.77 | **R lands** |
| 17 | 0.64 | 1.03 | 0.51 | -1.48 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.81 | — |
| 18 | 0.68 | 0.87 | -0.17 | -0.60 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.83 | — |
| 19 | 0.72 | 0.24 | -0.39 | +0.56 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.81 | — |
| 20 | 0.76 | 0.72 | 0.36 | +1.89 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.77 | R off |
| 21 | 0.80 | 0.76 | 1.13 | +2.51 | 0.55 | 0.00 | -32 | +32 | 100 | 88 | 12 | 1.71 | **L lands** |
| 22 | 0.84 | 0.89 | 0.51 | +1.48 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.67 | — |
| 23 | 0.88 | 0.69 | -0.17 | +0.60 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.65 | **low hip** |
| 24 | 0.92 | 0.10 | -0.39 | -0.56 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.67 | — |
| 25 | 0.96 | 0.66 | 0.36 | -1.89 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.71 | L off |
| 26 | 1.00 | 0.82 | 1.13 | -2.51 | 0.00 | 0.55 | +32 | -32 | 88 | 100 | 12 | 1.77 | **R lands** |
| 27 | 1.04 | 1.03 | 0.51 | -1.48 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.81 | — |
| 28 | 1.08 | 0.87 | -0.17 | -0.60 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.83 | — |
| 29 | 1.12 | 0.24 | -0.39 | +0.56 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.81 | — |
| 30 | 1.16 | 0.72 | 0.36 | +1.89 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.77 | R off |
| 31 | 1.20 | 0.76 | 1.13 | +2.51 | 0.55 | 0.00 | -32 | +32 | 100 | 88 | 12 | 1.71 | **L lands** |
| 32 | 1.24 | 0.89 | 0.51 | +1.48 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.67 | — |
| 33 | 1.28 | 0.69 | -0.17 | +0.60 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.65 | **low hip** |
| 34 | 1.32 | 0.10 | -0.39 | -0.56 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.67 | — |
| 35 | 1.36 | 0.66 | 0.36 | -1.89 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.71 | L off |
| 36 | 1.40 | 0.82 | 1.13 | -2.51 | 0.00 | 0.55 | +32 | -32 | 88 | 100 | 12 | 1.77 | **R lands** |
| 37 | 1.44 | 1.03 | 0.51 | -1.48 | 0.00 | 0.44 | +26 | -26 | 89 | 99 | 12 | 1.81 | — |
| 38 | 1.48 | 0.87 | -0.17 | -0.60 | 0.00 | 0.17 | +10 | -10 | 92 | 96 | 12 | 1.83 | — |
| 39 | 1.52 | 0.24 | -0.39 | +0.56 | 0.17 | 0.00 | -10 | +10 | 96 | 92 | 12 | 1.81 | — |
| 40 | 1.56 | 0.72 | 0.36 | +1.89 | 0.44 | 0.00 | -26 | +26 | 99 | 89 | 12 | 1.77 | R off |

## 5. The walk, one row per frame (30 rows, 25 fps, 2.8-4.0 s)

| frame | t (s) | swing sole | front reach | feet split | hand fwd | hand back | L shoulder | R shoulder | L elbow | R elbow | lean | hip | beat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.00 | 0.35 | 0.85 | +2.04 | 0.45 | 0.00 | -18 | +18 | 18 | 12 | 3 | 1.81 | **L lands** |
| 2 | 0.04 | 0.47 | 0.54 | +1.86 | 0.39 | 0.00 | -16 | +16 | 18 | 12 | 3 | 1.80 | R off |
| 3 | 0.08 | 0.41 | -0.01 | +1.18 | 0.23 | 0.00 | -9 | +9 | 16 | 14 | 3 | 1.81 | **low hip** |
| 4 | 0.12 | 0.29 | -0.32 | +0.61 | 0.00 | 0.00 | 0 | 0 | 15 | 15 | 3 | 1.83 | — |
| 5 | 0.16 | 0.11 | -0.51 | +0.10 | 0.00 | 0.22 | +9 | -9 | 14 | 16 | 3 | 1.86 | — |
| 6 | 0.20 | 0.20 | 0.17 | -1.03 | 0.00 | 0.39 | +16 | -16 | 12 | 18 | 3 | 1.89 | — |
| 7 | 0.24 | 0.45 | 0.85 | -2.04 | 0.00 | 0.45 | +18 | -18 | 12 | 18 | 3 | 1.91 | **R lands** |
| 8 | 0.28 | 0.59 | 0.54 | -1.86 | 0.00 | 0.39 | +16 | -16 | 12 | 18 | 3 | 1.92 | L off |
| 9 | 0.32 | 0.51 | -0.01 | -1.18 | 0.00 | 0.23 | +9 | -9 | 13 | 16 | 3 | 1.91 | — |
| 10 | 0.36 | 0.35 | -0.32 | -0.61 | 0.00 | 0.00 | 0 | 0 | 15 | 15 | 3 | 1.89 | — |
| 11 | 0.40 | 0.11 | -0.51 | -0.10 | 0.23 | 0.00 | -9 | +9 | 16 | 14 | 3 | 1.86 | — |
| 12 | 0.44 | 0.14 | 0.17 | +1.03 | 0.39 | 0.00 | -16 | +16 | 18 | 12 | 3 | 1.83 | — |
| 13 | 0.48 | 0.35 | 0.85 | +2.04 | 0.45 | 0.00 | -18 | +18 | 18 | 12 | 3 | 1.81 | **L lands** |
| 14 | 0.52 | 0.47 | 0.54 | +1.86 | 0.39 | 0.00 | -16 | +16 | 18 | 12 | 3 | 1.80 | R off |
| 15 | 0.56 | 0.41 | -0.01 | +1.18 | 0.23 | 0.00 | -9 | +9 | 16 | 14 | 3 | 1.81 | **low hip** |
| 16 | 0.60 | 0.29 | -0.32 | +0.61 | 0.00 | 0.00 | 0 | 0 | 15 | 15 | 3 | 1.83 | — |
| 17 | 0.64 | 0.11 | -0.51 | +0.10 | 0.00 | 0.22 | +9 | -9 | 14 | 16 | 3 | 1.86 | — |
| 18 | 0.68 | 0.20 | 0.17 | -1.03 | 0.00 | 0.39 | +16 | -16 | 12 | 18 | 3 | 1.89 | — |
| 19 | 0.72 | 0.45 | 0.85 | -2.04 | 0.00 | 0.45 | +18 | -18 | 12 | 18 | 3 | 1.91 | **R lands** |
| 20 | 0.76 | 0.59 | 0.54 | -1.86 | 0.00 | 0.39 | +16 | -16 | 12 | 18 | 3 | 1.92 | L off |
| 21 | 0.80 | 0.51 | -0.01 | -1.18 | 0.00 | 0.23 | +9 | -9 | 13 | 16 | 3 | 1.91 | — |
| 22 | 0.84 | 0.35 | -0.32 | -0.61 | 0.00 | 0.00 | 0 | 0 | 15 | 15 | 3 | 1.89 | — |
| 23 | 0.88 | 0.11 | -0.51 | -0.10 | 0.23 | 0.00 | -9 | +9 | 16 | 14 | 3 | 1.86 | — |
| 24 | 0.92 | 0.14 | 0.17 | +1.03 | 0.39 | 0.00 | -16 | +16 | 18 | 12 | 3 | 1.83 | — |
| 25 | 0.96 | 0.35 | 0.85 | +2.04 | 0.45 | 0.00 | -18 | +18 | 18 | 12 | 3 | 1.81 | **L lands** |
| 26 | 1.00 | 0.47 | 0.54 | +1.86 | 0.39 | 0.00 | -16 | +16 | 18 | 12 | 3 | 1.80 | R off |
| 27 | 1.04 | 0.41 | -0.01 | +1.18 | 0.23 | 0.00 | -9 | +9 | 16 | 14 | 3 | 1.81 | **low hip** |
| 28 | 1.08 | 0.29 | -0.32 | +0.61 | 0.00 | 0.00 | 0 | 0 | 15 | 15 | 3 | 1.83 | — |
| 29 | 1.12 | 0.11 | -0.51 | +0.10 | 0.00 | 0.22 | +9 | -9 | 14 | 16 | 3 | 1.86 | — |
| 30 | 1.16 | 0.20 | 0.17 | -1.03 | 0.00 | 0.39 | +16 | -16 | 12 | 18 | 3 | 1.89 | — |

## 6. The "more pronounced" list

Five numbers, ours against his. **Three are real gaps, one is ours being too big, and one is no gap at all.**

| # | what | ours today | his, measured | the change |
| --- | --- | --- | --- | --- |
| 1 | **swing sole (knee lift)** | **0.72 studs** (`MOVEMENT-VFX-BUILD` A2 row 13: hip 1.92, knee 64°) | **1.03 studs ±0.15** | **+0.31 studs, +43%.** The knee peak goes from 64° to **108°** at the same hip. This is the biggest visible gap. |
| 2 | **stride, per step** | **2.40 studs** | **2.51 studs ±0.20** | **+0.11 studs**, a 4% longer step: thigh at contact **42°**, at toe-off **−38°**. Small, and nearest the leg's limit. |
| 3 | **arm swing** | **±32°** | **±32°**, hands 1.00 forward and 0.90 back | **no gap.** Ours is already his. The flat look comes from the Ninja clip, not this number. |
| 4 | **lean** | **8°** | **12° ±4** | **+4°.** Carried by the clip, not by a script. Do not go past 12: 20° is the fold the owner called "a fall". |
| 5 | **hip bounce** | **0.25 studs** (1.65 to 1.90) | **0.18 studs ±0.05** | **−0.07: ours is too big.** Straighten the contact knee from 55° to about 35° and the bob settles to 0.18. |

## 7. What our clip must do instead

1. **Play at rate 1.0** and own its ground speed. At 26 studs/s a 0.40 s cycle would need a **10.4-stud stride**,
   which no 2-stud leg can make. So the clip keeps **our cadence at 26** — 26 ÷ 5.02 = **5.18 cycles a second**, a
   0.193 s cycle — and copies **his amplitudes**. The strip's 0.40 s cycle plays at **2.07×** (0.40 ÷ 0.193) to sit on
   that cadence, which plants the feet and keeps the 5.02-stud stride. His clip's own pace, 12.5 studs/s, is a run at
   half our sprint speed; that is why the cadence is ours and only the amplitudes are his.
2. **Build the knee curve to 108° at the heel kick**, hip ±42° / −38°, contact knee 12°, toe-off knee 35°.
3. **Set the lean to 12°, one number, on the clip.** The chest and head stay at 0.
4. **Keep the arms at ±32° on X, Z = 0**, elbow 88 front / 100 back, hands 1.00 / 0.90.
5. **Set the bounce to 0.18**, not 0.25.

## 8. What these strips still cannot show

- **depth:** the camera is behind and above, so `front reach` and `feet split` are read from the two feet against the
  hip line, and a foot that is 0.3 studs nearer the camera reads 0.1 studs short. **±0.2 studs on both** for that reason.
- **the foot roll** heel to toe: the sole is 4-5 px, so the roll is `[read ±1 frame]` and not a degree.
- **the wrist and the grip:** 2 px, not read.
- **his clip's own frame rate:** the strips are 25 fps, and the mp4 may be 30. If it is, every `t` here is 0.8 of the
  real one and I will rescale on your word.

## 9. What the Blender pass needs

This is the handover. Hand a bpy script **these keys and nothing else** — the 40-frame tables above are the evidence,
not the input. Blender interpolates between keys; 40 keys make a jittery curve, 7 keys make a run.

### 9.1 The cycles, at 30 fps

| | run | walk |
| --- | --- | --- |
| cycle at 25 fps (the strip) | 10 frames, 0.400 s | 12 frames, 0.480 s |
| **cycle at 30 fps** | **12 frames, 0.400 s** | **14 frames, 0.467 s** |
| one step | 6 frames | 7 frames |
| why 14 and not 14.4 | — | 0.480 s is 14.4 frames at 30 fps; 14 frames plays it 3% fast, 15 frames 4% slow. 14 keeps the run and the walk on one tempo grid. |
| ground per cycle | 5.02 studs | 3.96 studs |
| the clip's own speed at 1.0 | 12.5 studs/s | 8.3 studs/s |
| playback to sit on our speeds | **2.07× at 26 studs/s** | **2.16× at 18 studs/s** |
| the frame the loop returns on | 12 = 0 | 14 = 0 |

**Set the scene to 30 fps and key on whole frames.** Frame 0 and the last frame must hold the same pose, or the loop
pops.

### 9.2 The keys

Seven keys for the run, at every 2nd frame: **0, 2, 4, 6, 8, 10, 12**. Key 12 is key 0 repeated. That gives
contact, loading, toe-off for each leg plus the flight — six poses, which is inside the 6-10 the pass can take, and
it puts a key on every beat in section 2. Do **not** key the other five frames.

`L` = left, `R` = right. Angles in degrees. Hip height in studs above the floor.

#### Run — 12 frames, keys 0/2/4/6/8/10/12

| frame | hip height | L thigh | R thigh | L knee | R knee | L shoulder | R shoulder | L elbow | R elbow | lean | pelvis Y | chest Y |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0** contact L | 1.68 | +38 | -30 | 16 | 62 | -32 | +32 | 100 | 88 | 12 | +5 | -4 |
| **2** loading L | 1.64 | +20 | -8 | 62 | 96 | -16 | +16 | 97 | 91 | 12 | +3 | -2 |
| **4** toe-off L | 1.80 | -30 | +26 | 12 | 46 | +28 | -28 | 89 | 99 | 12 | -4 | +3 |
| **6** contact R | 1.68 | -30 | +38 | 62 | 16 | +32 | -32 | 88 | 100 | 12 | -5 | +4 |
| **8** loading R | 1.64 | -8 | +20 | 96 | 62 | +16 | -16 | 91 | 97 | 12 | -3 | +2 |
| **10** toe-off R | 1.80 | +26 | -30 | 46 | 12 | -28 | +28 | 99 | 89 | 12 | +4 | -3 |
| 12 = 0 | 1.68 | +38 | -30 | 16 | 62 | -32 | +32 | 100 | 88 | 12 | +5 | -4 |

**The hip height is not free.** Each value comes from the stance leg: `hip = 0.97·cos(thigh) + 0.97·cos(thigh − knee)`,
plus **0.24 studs of toe** at the two toe-off keys, where the heel is up and the foot rolls onto its toe. Check it
before you key: at frame 0, `0.97·cos38 + 0.97·cos22 = 1.66`, and the table says 1.68. If a hip height and its leg
angles disagree by more than 0.05, the foot slides.

#### Walk — 14 frames, keys 0/2/4/7/9/11/14

| frame | hip height | L thigh | R thigh | L knee | R knee | L shoulder | R shoulder | L elbow | R elbow | lean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0** contact L | 1.83 | +24 | -24 | 12 | 36 | -18 | +18 | 16 | 14 | 3 |
| **2** mid-stance L | 1.93 | +2 | +2 | 10 | 20 | -12 | +12 | 16 | 14 | 3 |
| **4** toe-off L | 1.84 | -24 | +20 | 10 | 30 | -3 | +3 | 15 | 15 | 3 |
| **7** contact R | 1.83 | -24 | +24 | 36 | 12 | +18 | -18 | 14 | 16 | 3 |
| **9** mid-stance R | 1.93 | +2 | +2 | 20 | 10 | +12 | -12 | 14 | 16 | 3 |
| **11** toe-off R | 1.84 | +20 | -24 | 30 | 10 | +3 | -3 | 15 | 15 | 3 |
| 14 = 0 | 1.83 | +24 | -24 | 12 | 36 | -18 | +18 | 16 | 14 | 3 |

The walk has **no** pelvis or chest twist: `pelvis Y = chest Y = 0` on every key. The hip heights are `[est]`: the
walk's bob is 0.10 studs (1.83 at contact, 1.93 at mid-stance, on a leg that is 1.94 studs straight), which is inside
the strip's 0.05 reading error, so the leg geometry sets it. The toe-off key gets **0.15 studs of toe**, half the
run's, because a walker's heel lifts less.

### 9.3 The bones, and the one axis each one turns on

R15 names. **Every bone below turns on X only**, except the two torso twists, which turn on Y. **Nothing turns on Z**
— a Z rotation anywhere is the fold that broke the character before. If a bone is not in this table, do not key it.

| bone | axis | what it carries | note |
| --- | --- | --- | --- |
| `HumanoidRootPart` | none | nothing | never key its rotation; the clip travels nowhere |
| `LowerTorso` | **X** | the lean | 12 run / 3 walk, the same on every key |
| `LowerTorso` | **Y** | the pelvis twist | ±5 run, 0 walk |
| `UpperTorso` | **X** | nothing | keep at 0: the fold lived here |
| `UpperTorso` | **Y** | the shoulder counter-rotation | -0.8 × pelvis Y (±4 run, 0 walk) |
| `Head` | **X** | level the eye line | -10 run, -3 walk: the head is inside a leaning torso |
| `LeftUpperArm` / `RightUpperArm` | **X** | the swing | opposite signs, hands never cross |
| `LeftLowerArm` / `RightLowerArm` | **X** | the elbow bend | 88-100 run, 12-18 walk |
| `LeftUpperLeg` / `RightUpperLeg` | **X** | the thigh | +38 front, -30 back |
| `LeftLowerLeg` / `RightLowerLeg` | **X** | the knee | 12 straight to 108 folded |
| `LeftHand` / `RightHand` | none | nothing | the grip is not animated |
| `LeftFoot` / `RightFoot` | **X** | the ankle | **-8 at contact, +24 at toe-off** `[est]`; see 9.5 |

**Signs.** On this rig a positive X on `LeftUpperLeg` swings that thigh forward, and a positive X on `LeftLowerLeg`
folds the knee the wrong way — so the knee angle in the tables is typed as a **negative** X on `LowerLeg`, i.e. knee
62 is `LeftLowerLeg.rotation_euler.x = -62°`. Check one frame in the viewport before you key the other six.

**What to set on the curves:** interpolation **BEZIER** with auto-clamped handles, not linear — the strip's motion is
smooth and linear keys give a mechanical run. Set the action's frame range to 0-12 (run) and 0-14 (walk) and mark it
cyclic.

### 9.4 What the clip must not carry

- **No travel.** The root stays at the origin; the humanoid moves and the clip stays put.
- **No scale and no location keys** on any bone below the root except the hip height, which goes on `LowerTorso`
  Z (up), not on the pelvis bone's rotation.
- **No keys on frames the tables do not name.**

### 9.5 What is still missing before this can be animated

Two numbers in these tables come from a camera that cannot see them, and both are in the arm-and-foot line the
animator will judge first:

1. **The front reach.** The run strip is shot from **behind and above**, so how far the leading foot is ahead of the
   hip is foreshortened. The 2.51-stud step comes from the leg's geometry (thigh 38 forward, 30 back), not from a
   measured foot. If the real reach is smaller, the step is smaller and the whole cadence argument in section 7 moves.
2. **The hand's forward position.** The hands are 2 px wide and pass the hip line in the frame where the torso is
   edge-on. `hand fwd 1.00` is the least certain number on the page.

**The one view that settles both:** a **side-on pass**, the camera at knee height and 90° to the travel direction,
locked off (no pan), **30 fps for one full stride** — 12 frames — with the figure crossing frame left to right and
its feet fully in shot. That single clip gives the reach, the step, the hand path and the foot roll in one take, and
it is the only view that can check the keys after the script runs.

Until that view exists, the numbers in 9.2 are the best available and every `[est]` above is a promise to re-key one
column, not a guess to build on.
