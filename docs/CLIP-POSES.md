# Clip to spec: what a clip gives us, and what it does not

The owner's question: copy the movement and the pickaxe swing from his gameplay clips into our Blender
rig. A clip gives the **timing** and the **pose order**. It does not give the **joint angles**: the
picture is a flat view of a rig we do not have, so an angle read from it would be a guess dressed as a
number. This tool measures what the picture holds and prints nothing it cannot see.

## Run it

```
python3 scripts/clip_poses.py --frames <folder of png/jpg> --fps 10 --name pickaxe-swing
python3 scripts/clip_poses.py --mp4 <clip.mp4> --fps 10 --name pickaxe-swing
```

**This workspace has no ffmpeg.** With no ffmpeg, `--mp4` prints one line and stops; the tool reads a
folder of frames instead. Make the frames on a machine that has ffmpeg:

```
ffmpeg -i clip.mp4 -vf fps=10 frames/f%04d.png
```

The rate you sample at is the rate the tool reports times against: `--fps 10` means frame 13 is 1.30 s.
Sample at the rate of the source (30 fps for a phone clip) and the times match the game.

## What it writes, under `captures/clips/<name>/`

| file | what it holds |
| --- | --- |
| `frames.png` | the contact sheet: one small picture per frame, in order, each with its frame number and its suggested label |
| `timing.md` | a table: frame, time in seconds, the suggested label, and the reason that frame was picked |
| `numbers.json` | length in frames and seconds, the spike frame (the likely contact), the two turnaround frames, and the list of what was not measured |

Every number carries its frame. The two turnaround frames are the likely **chamber** (the end of the
windup, before the spike) and the **end of follow** (where the motion turns back after it).

## The labels are suggestions

The tool cannot know intent. It detects **shape change**: the position of the brightest moving region,
frame by frame, and the frames where that motion starts, turns around or stops. It then offers a label
from a fixed set: `idle`, `windup start`, `windup peak`, `strike start`, `contact`, `follow`, `recover`,
`loop`. **A person looks at the contact sheet and confirms or renames every row.** A clip that swings at
the camera and a clip that winds up twice can carry the same labels; only eyes tell them apart.

## What it refuses to guess

- **Joint angles.** No shoulder, elbow or wrist angle is claimed. The numbers are screen positions in a
  scaled frame, not the rig.
- **Depth.** A 2D centroid cannot say how far a limb moved toward or away from the camera.
- **A still clip.** If no frame moves, it prints `no motion found`, writes no contact and no turnaround,
  and exits 3, so a still clip cannot pass as a spec.
- **A missing turnaround.** If the motion never turns around before or after the spike, it says so and
  leaves that field `null`. It does not invent one.

## The tests

`scripts/test/test_clip_poses.py` makes synthetic clips in a temporary folder, so the answer is known
before the tool reads it:

- a clip with a known spike at frame 13 lands on frame 13;
- its two turnarounds sit either side of that spike;
- the contact sheet holds one tile per frame;
- a still clip reports `no motion found` and exits 3;
- the timing table is in order, starts at `idle` and ends at `loop`, and every row has a reason;
- every number carries its frame, and no angle is present anywhere in the output.

No ffmpeg, no video file, and no Studio are needed for any of that.
