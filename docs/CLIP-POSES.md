# Clip to spec: what a clip gives us, and what it does not

The owner's question: copy the movement and the pickaxe swing from his gameplay clips into our Blender
rig. A clip gives the **timing** and the **pose order**. It does not give the **joint angles**: the
picture is a flat view of a rig we do not have, so an angle read from it would be a guess dressed as a
number.

A phone clip also holds two things that are not the move: **cuts** between takes, and **burned-in text** -
subtitles, a name plate, a progress bar. The tool separates both from the motion, and it measures **one
move at a time** on request.

**A clip gives a length and an order, so a swing copied from a clip should be that length.** The owner's
seraph swing is **1.0 to 1.2 s** (37 frames in the first range, 25 in the second, at 30 fps). Our game swing
is **0.667 s** (20 frames at 30 fps, contact on frame 7) because that is the owner's own spec, repeated in his
words after a longer retime was tried and taken out. The numbers are his call, not the tool's.

## Frame rate of the owner's clips

The owner's mp4s are variable-rate screen recordings, about **62 fps** for `8865` and `8866` and **49 to 69** across the rest, so every strip we cut samples **one frame per 0.04 s of real time** (25 fps) and no table is rescaled to the file's own rate.

## Run it

Plain Python 3 and nothing else: no numpy, no PIL, no pip step. PGM, PPM and PNG frames are read by
the tool itself, and the contact sheet is written with `zlib`. It runs on a machine with nothing
installed.

```
python3 scripts/clip_poses.py --frames frames --fps 30 --name seraph \
        --segment 14.0:15.2 --segment 19.6:20.4
```

**Make the frames with ffmpeg**, on a machine that has it:

```
ffmpeg -i clip.mp4 -vf fps=30 frames/f%04d.png                          # PNG, 8 bit grey or RGB
ffmpeg -i clip.mp4 -vf fps=30,format=gray -f image2 frames/f%04d.pgm    # the smaller grey frames
```

The PGM line is the one to use for measurement: grey is all the tool measures, and a frame already 160
wide costs about **0.01 ms** to read. A 1200 x 540 PNG costs about **55 ms** a frame to read and scale
(38 s for 681 frames); the measurement is under 1 ms a frame either way. `--fps` is the rate the times
are divided by, so sample at the source rate and the seconds match the game.

With no ffmpeg, `--mp4` prints one line and stops; the frame folder is the normal input.

**A frame it cannot read stops the run.** The tool prints `cannot read this frame: <path>: <reason>`,
the name of the file, and exits 2. It does not skip the frame, and it does not guess what was in it.

## The three rules that keep a phone clip honest

**1. A cut is not a swing.** A cut changes most of the picture at once. Any frame where **55% or more of
the full frame changes** is recorded as a cut: the measurement is reset there, the cut can never be a
contact, and the frames are printed as their own list (`cuts, not moves: 412 (13.73 s), 574 (19.13 s)`).
The frame difference is the test, not the size of the motion, because a cut is huge everywhere while a
limb is small and local.

**2. Burned-in text is not a limb.** The motion is measured in the **middle band** of the frame by
default: the middle **60% of the height** and the middle **80% of the width**. Subtitles at the bottom, a
name plate at the top and a progress bar at the edge are outside it. `--band height:width` changes it,
for example `--band 1.0:1.0` to measure the whole frame and see what the text does to the numbers.

**3. One swing at a time.** `--segment 14.0:15.2` measures only that range and reports the four numbers
for that move: **length** in frames and seconds, **chamber** (the turn before the spike), **contact** (the
biggest frame change in the band), and **end of follow** (the turn after the spike). Repeat the flag for
more than one move. If a cut falls inside the range, the tool says so and the numbers avoid it.

## What it writes, under `captures/clips/<name>/`

| file | what it holds |
| --- | --- |
| `frames.png` | the contact sheet: one small picture per frame, in order, with the frame number and any suggested label or `cut` |
| `timing.md` | per segment: length, chamber, contact, end of follow; then the frame table with the suggested label and the reason |
| `numbers.json` | length in frames and seconds, the band, the cuts, and per segment the contact, chamber and end of follow - each with its frame and time |

Every number carries its frame.

## The labels are suggestions

The tool cannot know intent. It detects **shape change**: the position of the brightest moving region in
the band, frame by frame, and the frames where motion turns around or stops. It offers a label from a
fixed set: `idle`, `windup start`, `windup peak`, `strike start`, `contact`, `follow`, `recover`, `loop`.
**A person looks at the contact sheet and confirms or renames every row.**

## What it refuses to guess

- **Joint angles.** No shoulder, elbow or wrist angle is claimed. The numbers are screen positions in a
  scaled frame, not the rig.
- **Depth.** A 2D centroid cannot say how far a limb moved toward or away from the camera.
- **A cut as a contact.** A cut is reported as a cut and reset, never as a hit.
- **A still clip or a still segment.** It prints `no motion found`, writes no contact and no turnaround,
  and exits 3, so a still clip cannot pass as a spec.
- **A missing turnaround.** The field stays `null` and it says so; it does not invent a chamber.

## "Chamber not found" on the owner's clip

The owner ran the tool on the seraph clip. Both ranges came back with **chamber: not found** and with the
contact on the **first frame of the range** (421 = 14.033 s, the first frame after 14.00; 588 = 19.600 s,
exactly 19.60). Two readings are possible, and the numbers pick one:

- **The range starts mid-move.** If the biggest frame change in a range is its first frame, the change
  that starts the move happened between the frame before the range and the range's first frame. The
  wind-up comes before the strike, so a wind-up that lies before 14.00 s is outside the measured range and
  no turnaround exists inside it. **This is what the numbers say.** Try `--segment 13.4:15.2` before
  concluding anything about the clip.
- **The bar was too strict.** On a slow wind-up the moving region can step under 0.6 scaled px a frame,
  and the old bar could not see the reversal. That is a tool fault, so it is fixed: the bar is now
  **0.45 px each side of the sign change**, proven by two tests (a one-pixel-a-frame wind-up is found; a
  forward-only move still reports no chamber).

What is not claimed: that his clip has no wind-up. No frame of his clip is in this workspace, so it was
not measured here. The verdict comes from his printed numbers and it points at the range, with the tool's
bar now lowered as well.

## The real fixture

`scripts/test/fixtures/seraph/` holds **six real frames** of a swing, as grey PGM at 160 wide, with
`expected.json` beside them: 73 KB in total, under the 200 KB cap. The test runs the whole path - read,
band, cut, segment, spike - on those frames and compares every number to the file.

The frames now in the folder are six of **our own** swing captures (`captures/p160/swing-f4,-f7,-f12.png`
and `captures/p124/swing-01,-02,-03.jpg`), two takes, so frame 3 is a real cut. The owner's six seraph
frames (source frames 405, 412, 421, 430, 445, 452 - 14.00 to 15.07 s of his clip) were sent as
attachments in chat, not as files in this workspace, so they could not be converted here. When they are
saved as `f001.png` ... `f006.png` in this folder:

```
python3 tools/png_to_pgm.py scripts/test/fixtures/seraph   # grey PGM, 160 wide, from the PNGs
python3 scripts/clip_poses.py --frames scripts/test/fixtures/seraph --fps 30 --name seraph --out captures/clips
# then copy the contact, chamber, follow and table from captures/clips/seraph/numbers.json into expected.json
```

## The tests

`scripts/test/test_clip_poses.py` makes synthetic clips in a temporary folder, so the answer is known
before the tool reads it:

- a clip with a known spike at frame 13 lands on frame 13, and its two turnarounds sit either side;
- a clip with a scene change at frame 10 reports frame 10 as a cut and puts the contact at 13, not 10;
- a clip with a subtitle strip at the top and a bar at the bottom still finds the swing at 13;
- a segment reports one move: its frames, its seconds, and the four numbers, with the contact inside the
  range;
- two segments report two moves;
- a still clip and a still segment both say `no motion found` and exit 3;
- the table is in order, starts at `idle` and ends at `loop`, every row has a reason, every number carries
  its frame, and no angle appears anywhere in the output.

No ffmpeg, no video file, and no Studio are needed for any of that.
