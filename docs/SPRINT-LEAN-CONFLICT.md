# SPRINT-LEAN-CONFLICT - what the clips support for the sprint lean

This page settles one conflict, from the repo and the clips only. No Studio, no game code and no config
was changed. The two claims disagree by about 14 degrees:

- **30-35 degrees** is the target in `plans/MOVEMENT-CLOSE-READ.md` section 1, attributed to an
  "owner's close read", and our R6 Play proof measured our own rig at **31.6 mean / 32 peak** and recorded
  it PASS in `docs/R6-ACCEPTANCE.md` rows 5 and 6.
- **18-20 degrees** is the sprint lean in the handoff's second close read (`buffy-notes.md` section 4),
  which also says the run is 8-12 degrees and that "our 32 degree sprint lean is too much and is not in
  the reference. Drop it."

**Verdict:** the clips support a sprint lean in the low-to-high teens, peaking at about **18-20 degrees**
at the sprint start/held sprint, with a steady run near **8-12 degrees**. No clip measurement in the repo
reads 30-35 degrees. The 31.6/32 reading is a Play measure of our own character, not a measurement of the
owner's clips. **Recommendation: move the sprint target to 18-20 degrees** (run 8-12), and use one real
side-on stop-motion MP4 read only if the owner wants the exact number inside the 12-20 band. The sheets
in the repo cannot give that exact number.

## 1. The two claims, and what each one actually is

| claim | where it is written | what the record actually holds |
| --- | --- | --- |
| **30-35 degrees** sprint lean | `plans/MOVEMENT-CLOSE-READ.md` section 1; `plans/FEEL-PASS.md` (commit `39be1e90`) says "the owner's earlier close read was 30-35 at sprint"; older `plans/RUN-CYCLE.md` also repeated it | A target number with no clip frame table. `FEEL-PASS` itself lowers it to 26 for a "slight" lean. No repo page gives a clip frame, sheet time or pixel reading that measures 30-35. |
| **31.6 mean / 32 peak PASS** | `plans/MOVEMENT-CLOSE-READ.md` section 2; `docs/R6-ACCEPTANCE.md` rows 5 and 6 and the second Play proof; `captures/r6-accept/proof-fix.md`; `BOARD-BUFFY.md` / `BOARD-BOOFY.md` | A Play read of **our** R6 rig with WalkSpeed held at 26: hip X 32, neck X -32, fov 73. The acceptance rows test that legs never pass the torso and that stock walk/run show; they do not test the clip angle. The PASS says our build reaches the target it was built to, not that the clip shows 30-35. |
| **18-20 degrees** sprint lean | `buffy-notes.md` section 4 (second close read, 2026-12-13), "Corrections to our earlier read" | Part of a later correction of the earlier read. It gives run 8-12, sprint "up to 18-20 on the sprint and held there", and says 32 is too much and "Drop it". It matches the measured clip reads below. |

The second close read is dated after the earlier read and is written as a correction, so on the owner's
own record the later number is 18-20. The 30-35 line is the earlier number, kept alive by the target in
`MOVEMENT-CLOSE-READ`.

## 2. Clip evidence in the repo

These are the only clip readings with a method in the repo. All of them read the same 8866 sprint clip.

| source | clip and window | lean reading | error | note |
| --- | --- | --- | --- | --- |
| `buffy-notes.md` section 2 (owner's read) | 8866 (3).mp4, 40 frames at 25 fps, 5.0-6.6 s, camera behind and slightly above | 8-10 degrees, constant through the stride | not given | Same section also says "torso stays upright", head level, elbows near 90, shoulders 30-35. |
| `plans/RUN-CYCLE.md` sections 1, 3, 4, 6 | `run-stride.png`, 40 frames at 25 fps, 5.0-6.6 s of 8866 (3).mp4 | **12 degrees** across the whole cycle | **±4 degrees** | The most complete frame-by-frame read: every one of 40 rows has lean 12. Section 6 says "Do not go past 12: 20° is the fold the owner called 'a fall'." Section 8 states the camera is behind and above. |
| `plans/CLIP-SPEC-v2.md` section 2 | `b-8866` f5-f9, 4.35-8.69 s | hips **12 ±5**, chest **+4 ±4**, shoulders **16 ±6**, head **-8 ±4** | as listed | Called the clip's own maximum at a sprint start. The page says the build should take 8, not 16. It says the figure was side-on against wall vertical lines; the 31-sheet frames at 4.25-8.00 s show a rear/above view in an open arena with no wall, so the "side-on" premise does not hold. |
| `buffy-notes.md` section 4 (second close read) | the four movement clips, 8866 sprint | run 8-12; sprint **up to 18-20**, held, does not grow past that | not given | Explicitly calls our 32 too much and says drop it. |
| `docs/BLENDER-KNOWLEDGE.md` | synthesis of `plans/CLIP-SPEC-v2.md` | 16 is the clip's own maximum at a sprint start; build takes 8; 20 is the "fold" the owner called "a fall" | — | Records the fold lesson against building 16 or more. |

No repo clip measurement reads 30-35. Every measured clip read is between 8 and 20.

## 3. Readings taken from the 31 study sheets (this check)

The 31 pictures in `clip-study-sheets-31-frames-pages.pdf` are 23 strip sheets (8865 four, 8866 five,
8867 six, 8868 eight) plus one grid of 8 close-ups. Each 8866 sheet is a 1920 x 1064 px strip holding 16
frames in a 4 x 4 grid, each frame 480 x 270 px, at 0.25 s per frame (4 frames per second). The figure is
50-100 px tall and the torso block is about 20-35 px tall. The horizon in the frames sits about 105 px
down from the top of a 270 px frame, so the camera looks slightly down (about 5 degrees) with no
measurable roll; screen vertical is the world vertical to within a few degrees near the figure.

**Method.** For each frame, the dark torso block's left and right pixel columns were read row by row and
a robust line (Theil-Sen median slope) was fitted to each visible edge. Screen-plane tilt is reported
against screen vertical, positive = torso top toward screen left. Error bar: ±1 px edge location over a
20-35 px torso is 2-3 degrees; arm/hand occlusion and the choice of torso edge adds 4-5 degrees; the
quoted error is the combined **±6 degrees** (round, ±5 where both edges agree). View direction is a
separate uncertainty and is not in the error bar (section 4).

| 8866 sheet, cell | time (s) | view | figure height (px) | torso screen tilt from vertical | error |
| --- | --- | --- | --- | --- | --- |
| sheet 1, row 3 col 3 | 2.50 | rear/above, sprint start | 67 | 0° | ±6° |
| sheet 1, row 4 col 1 | 3.00 | rear/above | 63 | 0° | ±6° |
| sheet 2, row 1 col 2 | 4.25 | rear/above | 64 | +2° | ±6° |
| sheet 2, row 2 col 3 | 5.50 | rear/above | 88 | +5° | ±6° |
| sheet 2, row 3 col 1 | 6.00 | rear/above | 97 | +2° | ±6° |
| sheet 3, row 2 col 3 | 9.50 | rear-quarter | 94 | +3° | ±6° |
| sheet 3, row 3 col 1 | 10.00 | rear-quarter | 58 | +14° | ±6° |
| sheet 3, row 3 col 4 | 10.75 | rear-quarter | 88 | +6° | ±6° |
| sheet 3, row 4 col 1 | 11.00 | rear-quarter | 96 | +3° | ±6° |
| sheet 4, row 1 col 3 | 12.50 | rear-quarter | 93 | -3° | ±5° |

Sheet starts: sheet 1 = 0.00-3.75 s, sheet 2 = 4.00-7.75 s, sheet 3 = 8.00-11.75 s, sheet 4 =
12.00-15.75 s, sheet 5 = 16.00 s to end. The sprint is running from 2.50 s to about 12.75 s; sheet 4 then
cuts to the crouch/crawl title.

**Close-up panels.** The two sprint close-ups ("sprint side" and "sprint start") are 6 x 5 panels labelled
from 0.000 s in 0.025 s steps (30 panels, 0.000-0.725 s). "Sprint start" is the same 8866 start around
2.0-2.7 s (standing, then leans). "Sprint side" is the same 8866 turn around 10.0-10.7 s, not a true
side-on camera. Each panel is 100 px wide with a 45 px letterbox, so the figure is only about 45 px tall;
the error is at least ±8°. They confirm the same silhouettes and are not used as numbers.

**Sign caution.** The screen tilt direction follows the camera in the frames, not the travel direction.
At 10.00 s the largest clean screen tilt is 14 ±6 degrees; at 10.75-11.00 s it falls back to 3-6 degrees
while the stride and arms swing across the view. A whole-figure line from head to feet, instead of the
torso, reads 16-33 degrees at 10.75-11.50 s because the trailing leg moves the foot centre. That is
stride, not torso lean, and it is a likely source of an inflated "close read" from a rear view.

## 4. What the sheets can and cannot measure

**Can measure:**
- cadence and timing: 0.25 s between sheets frames, 16-frame windows per sheet;
- pose order: standing start, forward lean at the start, upright-looking torso through the run, leg
  drive and arm counter-swing, turn frames 9-13 s;
- the screen-plane tilt of the torso block, as in section 3;
- presence of the HUD items in the clip (stamina bar, title text), the open arena, and the absence of any
  wall or locked side-on camera.

**Cannot measure:**
- **the true forward (sagittal) lean.** Every sprint frame in 8866, including the two close-ups, is seen
  from behind and above. With camera pitch p (about 5 degrees), travel yaw y from the camera axis and true
  lean L, the screen tilt is roughly

  `theta = atan( sin L * sin y / (cos L * cos p + sin L * cos y * sin p) )`

  so `theta <= L`, and at `y = 0` (running straight away from the camera) a 30 degree lean projects to a
  near-vertical torso on screen. The 0-5 degree readings at 2.50-6.00 s therefore do not disprove any
  lean; they show the torso block is upright in the screen plane, not the sagittal angle.
- **a side-on angle.** The labels "sprint side" do not come with a side-on camera. A locked camera at 90
  degrees to travel, knee or hip height, no pan, 30 or 60 fps for one full stride is not in these sheets
  and was not in the repo's frame strips either.
- **a decision between 18-20 and 30-35 in a rear-quarter view.** In the turn frames where y is not small,
  a 30-32 degree lean would give a larger screen tilt than was read: at y = 45 degrees the projection above
  gives about 13 degrees for L = 18 and about 22 degrees for L = 32. Measured values there are 3-14
  degrees (largest 14 ±6 at 10.00 s), which sits with 15-20 degrees, not with 32 unless y were under
  about 20 degrees. The frames show the legs and arms swung across the view, so y is not that small. This
  is a consistency check, not a joint-angle measurement.
- **joint angles, depth, stride length, elbow/knee angles, foot roll, yaw or the exact camera pose.**
  At 480 x 270 px the torso is 20-35 px tall; 1 px is 3-5 degrees, compression and motion blur are
  visible, and there is no calibration of the camera.

So the sheets alone say: the torso block is not visibly folded, its screen tilt is 0-14 degrees in the
sampled sprint frames, and no frame shows a 30-35 degree torso tilt. They cannot by themselves prove the
sagittal angle. The clip's own fine-strip reads in section 2, which had more frames per stride (25 fps
over 40 frames at 5.0-6.6 s), are the closest thing to a measurement, and they read 12 ±4 degrees (and
16 ±6 at the sprint start in `CLIP-SPEC-v2`).

## 5. What the verdict changes, and what it does not

- **Clips support 18-20 degrees at the sprint, 8-12 at the run.** The handoff's second close read says
  18-20 and calls 32 too much; the fine-strip read is 12 ±4; the clip's own maximum is about 16 ±6 at the
  sprint start; the fold lesson says not to build past 12-16. No recorded clip measurement reaches 30-35.
- **The 31.6/32 PASS is not clip evidence.** It is our rig matching the 30-35 target that was written
  before the second close read corrected it. Rows 5 and 6 of `docs/R6-ACCEPTANCE.md` still pass for what
  they test (legs stay below the torso; stock walk/run show); no row there was a clip-angle match.
- **Recommendation to the owner:** move the sprint lean target to **18-20 degrees** (run 8-12) and do
  not keep 30-35. If the exact number inside 12-20 matters, order **one real MP4 read**: a locked side-on
  camera at 90 degrees to travel (knee/hip height, no pan), 30 or 60 fps, one full stride crossing the
  frame, with the same pixel method used here. Until that clip exists, 18-20 is the best single target
  the owner's clips support.
- **No code or config changed in this pass.** `MovePose.luau` still carries the old 30-35 target and the
  movement stream waits on the owner's ruling (`plans/MOVEMENT-CLOSE-READ.md`, `plans/MOVEMENT-PLAY-PROOF.md`).
  Locked speeds 18 and 26 are untouched. This page is the repo-side ruling on the evidence; applying
  18-20 is a separate movement edit after the owner confirms.

## 6. Sources and how to re-check

- `buffy-notes.md` sections 2 and 4; `plans/RUN-CYCLE.md`; `plans/CLIP-SPEC-v2.md` section 2;
  `plans/MOVEMENT-CLOSE-READ.md`; `plans/FEEL-PASS.md` (commit `39be1e90`); `docs/R6-ACCEPTANCE.md`;
  `docs/BLENDER-KNOWLEDGE.md`.
- `clip-study-sheets-31-frames-pages.pdf`: page 3 holds the 8866 five-sheet strip as one embedded JPEG
  (1920 x 5320 px, `DCTDecode`). Extract it with stdlib `zlib`/regex on the PDF object stream and split it
  into five 1920 x 1064 px sheets, then each sheet into a 4 x 4 grid of 480 x 270 px frames. Frames from
  2.50 to 12.75 s in 0.25 s steps were extracted for this check. Page 1 is the contents page; page 6 is
  the close-up grid (2400 x 1100 px, 4 x 2 panels of 600 x 550 px).
- No existing source, plan, board note other than the new `BOARD-BUFFY.md` heading, `SAVE-LOCK.md`,
  `BOARD-BOOFY.md`, `RusticShapes.luau` or parked file was changed.
