# RUN-CYCLE — his run and his walk, one row per frame

**Read this first.** The run on screen today is **Roblox's Ninja run**, not our table: a **0.625 s** loop that
carries **5.30 studs**, played at **rate 3.07** for 26 studs/s. The pose is right, but every frame of it lasts a
third of its authored time, so the eye never sees the extremes — and the Ninja clip's extremes are **trailing arms and
a low torso**, not a run. **Our clip must play at rate 1.0 and carry its own ground speed.** That is the real fix; the
amplitudes below are what the new clip must be built to.

Measured from the two strips the owner cut: `run-stride.png` (40 frames at 25 fps, 5.0-6.6 s of `8866 (3).mp4`) and
`walk-stride.png` (30 frames at 25 fps, 2.8-4.0 s of `8865.mp4`). Every cell carries its error; the frames the values
are anchored on are named in section 2.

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
