# Blender animations

The animations are authored in Blender and the game plays them as real animation assets. This page is the
pipe: rig, poses, a check frame, the `.rbxmx`, and the two ways that file reaches the place. The art is the
owner's; this pipe only carries it.

## What is where

| Path | What it is |
| --- | --- |
| `blender/r15_rig.py` | Builds the R15 armature in Blender, headless. Bone names and parents are the Roblox ones, so a pose reads the same in Blender and in the asset. Saves `blender/r15-rig.blend`. |
| `blender/poses.py` | The pose tables: `bone -> (rx, ry, rz)` in degrees, keyed by frame. `CLIPS` gives each clip's last frame, its keys and its fps. |
| `tools/pose_to_rbxmx.py` | Writes a pose table as a `KeyframeSequence` `.rbxmx` - the file Roblox uploads as an Animation. |
| `tools/check_rbxmx.py` | Reads the `.rbxmx` back as XML, offline, and refuses a bad one. |
| `blender/out/` | The exported assets, one `.rbxmx` per clip. |

## Run Blender headless

Blender 4.5 needs four graphics libraries that the machine does not carry by default. Put them on
`LD_LIBRARY_PATH` or Blender stops before it draws anything:

```
LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/r15_rig.py
```

`-b` is background: no window, no GPU window, so this runs on the desk and on the build machine. That one
line also prints the sixteen bone names it made.

## Pose a frame and render a check

A pose is a dict: part name -> `(rx, ry, rz)` in degrees. The angles are an **XYZ euler: X first, then Y,
then Z**, which is the matrix `Rz * Ry * Rx`. The exporter and the renderer both read them that way, so a
frame that looks right in Blender reads right in the asset. A part the table leaves out is written at zero
(the rest pose), and a table only ever names parts from the R15 list.

The swing table is `hg-swing`: keys on frames 0, 4, 7, 12 and 20 at 30 fps, with the contact on frame 7.
Frame 4 is the chamber, frame 12 the follow-through, and frame 20 lands back on the idle pose. The walk and
the swing will be refined frame by frame against the owner's clip; each refinement is one table edit and one
run.

**The clip we export and the clip the game plays are the same 20 frames.** `PickaxeClip` owns the frame count,
the contact frame and the fps; this table and the export follow it, and `pose_to_rbxmx.py` refuses a table whose
length, contact frame or fps disagree with that file. One number, one place.

## Export

```
python3 tools/pose_to_rbxmx.py --clip hg-swing
```

That writes `blender/out/hg-swing.rbxmx`. The flags:

- `--out PATH` writes somewhere else.
- `--priority Action` is the default; `Action2`, `Action3`, `Movement` and the rest of the Roblox list work too.
- `--loop` sets `Loop = true`. Off by default, because a swing plays once.
- `--name "HG Swing"` sets the asset name; the clip name is the default.
- `--list` prints the clips in the pose file.

The file holds one `Keyframe` per key at `Time = frame / fps`, and inside each key a `Pose` per R15 part,
nested the way Roblox nests them: `HumanoidRootPart` holds `LowerTorso`, which holds `UpperTorso` (with
`Head` and both arms) and both legs. Pose names are the part names exactly: `UpperTorso`, `RightUpperArm`,
`LeftFoot` and so on.

## Check it before it leaves

```
python3 tools/check_rbxmx.py --file blender/out/hg-swing.rbxmx --clip hg-swing --contact 7
```

It parses the file as XML - it does not trust the writer - and reads every angle back out of its `CFrame`.
It **refuses** the file when:

- the root is not a `KeyframeSequence`, or `Loop` and `Priority` are not what the clip asks for;
- a key time is not a whole frame divided by the fps, or two keys share a time;
- a key sits past the clip's last frame, or a key the table has is missing from the file;
- a pose names something that is not an R15 part, or one of the sixteen parts has no pose;
- an angle comes back more than **0.01 degrees** away from the table;
- `--contact 7` is given and the contact key is not on frame 7 (`7 / 30 s`).

It prints every fault it finds and exits 1. Exit 0 means the file is the table. It reads no network and uses
only the standard library, so it runs on a plain Python 3 - the same as the exporter.

## Two ways to reach the game

1. **Upload it as an asset.** Send the `.rbxmx` to the Open Cloud asset endpoint for an Animation. The
   place then points its `Animation` object at the new asset id. This needs the API key, so it is a step a
   person runs, not this pipe.
2. **Drop it in the place.** Put the `KeyframeSequence` in the place and let an `Animator` load it, with
   `animator:LoadAnimation(sequence)`. No upload, no key, good for a fast look at a pose.

Neither way changes game code by itself, and nothing here pushes to the place.

## Set the libraries up on a machine that has none

On this cloud image there is no apt and Blender links libraries the image does not ship. `tools/blender_env.py`
does the setup without root: it fetches the Debian 12 (bookworm) packages that hold the libraries, unpacks only
the `.so` files into `.tools/libs2` and writes the loader symlinks.

```bash
# Blender itself, about 360 MB, into the workspace (not the repo)
curl -L -o .tools/blender.tar.xz https://download.blender.org/release/Blender4.5/blender-4.5.0-linux-x64.tar.xz
tar -xf .tools/blender.tar.xz -C .tools

# the libraries, then the run line it prints
python3 tools/blender_env.py
```

The list in that script is eighteen packages, not the fifteen it started with: on this image `libxcb1`, `libsm6`
and `libice6` were missing as well. To find what a fresh image still lacks:

```bash
LD_LIBRARY_PATH=$PWD/.tools/libs2 ldd .tools/blender-4.5.0-linux-x64/blender | grep "not found"
```

`.tools/` and `blender/*.blend` are in `.gitignore`; both are rebuildable.

## Render a check frame

```bash
# the idle, both halves of the walk and every swing key, into captures/blender/
LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/render_check.py -- --clip all

# one clip, one swing frame
LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/render_check.py -- --clip swing --frame 7
```

`--clip` is `idle`, `walk`, `swing` or `all`. The files are `captures/blender/idle.png`, `walk-a.png`,
`walk-b.png` and `swing-00`, `swing-04`, `swing-07`, `swing-12`, `swing-20`. The body is one box per bone, bound
by vertex groups and one armature modifier, so it needs no texture and no GPU. The render is Cycles on the CPU at
**8 samples**, 640 by 640, about five seconds a frame here.

How to use the loop: put the render beside the owner's clip frame at the same moment, look at the three things
that show first — the hands, the feet and which way the chest faces — then change a table, not the render, and
render the same frame again.

## The axes, measured on the rig

`blender/poses.py` stays in Roblox terms, because the exporter converts it and `scripts/test/test_pose_to_rbxmx.py`
pins those numbers. The rig rests in a T-pose, though, so three of those numbers do not read the same when they
are put on the Blender bones. `blender/render_poses.py` is the render view: the same keys, measured.

| what | Roblox table | the Blender rig |
| --- | --- | --- |
| arms down | `(0, 0, ±8)` on the shoulders | about `-88` on `rx`: the rest pose is arms out |
| foot forward | `rx` positive | `rx` negative |
| chest turns left | `rz` positive | `rz` positive turns it to the character's right, so the sign flips |

Nothing else moved: the frames, the keys, the fps and the contact frame on frame 7 are the same in both files.
