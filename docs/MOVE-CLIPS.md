# Movement clips, pass 172

The owner asked for moving clips, matched frame for frame to his own mp4s and sheets.

## What the tunnel allows

One still costs about 1.35 s through the bridge. A burst of 15 stills a second is **not possible**: the fastest
honest clip here is **0.74 stills a second**, so every mp4 below is encoded at `-framerate 1/1.35` and plays at the
real time it was taken, not slowed down to look smooth. A 0.667 s pickaxe swing falls between two stills.

## The grip

The pickaxe was never unwelded. The weld is the place's own `HGGrip` Motor6D on `RightHand` to the tool `Handle`;
the check looked for `RightGrip` and read false. Read in Play, server side:
`tool Wood Pickaxe | HGGrip true | Part0 RightHand | Part1 Handle | welded true`.

## The clips

| Clip | File | Still count |
|---|---|---|
| idle, arms down | `captures/p172-idle.mp4` | 18 |
| walk at 18 | `captures/p172-walk.mp4` | 18 |
| sprint at 26 | `captures/p172-sprint.mp4` | 18 |
| swing, 20 frames of clip | `captures/p172-swing.mp4` | 12 |

Strips of the same frames: `captures/p172-<name>-strip.png`. Stills: `captures/p172/`.

## What cannot be compared yet

`tools/clip_compare.py` needs **two mp4 files**. The owner's clips reached this chat as pictures (`a-8865-move.png`,
`f-8860-swing.png`), and neither sheet nor an mp4 of his is in the repository, so the two-row comparison has not run.
It needs his mp4s (or the sheets) committed to `captures/ref/` first.

## The stock R15, from Roblox's own words (pass 211)

1. "R15 rigs have at least 15 body parts and 15 main joints" — https://create.roblox.com/docs/characters/r6-only-to-r15-only. Our rig: 15 parts, 15 `Motor6D`, one per joint, same names.
2. The joint chain is documented as Root (HumanoidRootPart → LowerTorso), Waist, Neck, then Left/Right Shoulder → Elbow → Wrist and Hip → Knee → Ankle — https://create.roblox.com/docs/characters/r6-only-to-r15-only. Ours writes exactly those names.
3. "The default animation script scales a humanoid's movement animations based on how fast it is moving relative to the default speed of 16 studs/second" — https://create.roblox.com/docs/reference/engine/classes/Humanoid/WalkSpeed. Ours does the same in one line: `cadence = speed / stride`.
4. The shipped `Animate` script writes **no** `Motor6D` and no `Humanoid.WalkSpeed`; it only calls `AnimationTrack:AdjustWeight` and `AdjustSpeed`, scaling by `speed / 16` then `× 1.25` root-motion compensation, and blends walk to run between 0.5× and 1.0× of the base speed — https://raw.githubusercontent.com/Strixial/Roblox-Default-Scripts/main/animate.lua. One writer only: our `MovePoseRunner` writes `Motor6D.Transform`, the same channel an `AnimationTrack` writes, and the `Animator` stays destroyed.
5. Roblox documents no C0/C1 values and no arm rest pose: it only asks for a T/A/I-pose on export — https://create.roblox.com/docs/avatar/character-bodies/specifications. The rig we get from `CreateHumanoidModelFromDescription` rests arms down, so this file keeps that rest and adds no tilt of its own beyond the 4° that clears the hip.

Where our pose disagreed with that, and what changed in pass 211: the pose carried a sprint elbow (70°) and a sprint knee lift (0.85 studs of clearance) on the walk, no walk-to-run blend of the arm amplitude, and a lean 2° under the clip's. It now reads the clip's limb numbers per gait, and the arm swing scales with the gait the way `Animate` scales a track's weight, not with a second writer.
