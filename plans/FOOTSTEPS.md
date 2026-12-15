# FOOTSTEPS

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Master: "also make the walking sounds more clip clop unless ur in like grass then the ones rn work" and "make sure the movemtn sounds are on step well with the steps and not lagging behind or ahead".

## 1. What is there now

`client/FootDust.luau` is build-chat only and absent from this repo. The save note records one pooled emitter, step puffs at **2/s walk** and **3/s sprint**, and a **grass step sound**; it does not record the current `SoundId` or the grass line. Read those from `FootDust` in the place before editing. The timer is 0.500 s walk and 0.333 s sprint. Keep the grass sound exactly as it is.

## 2. The surface read

Use `humanoid.FloorMaterial`: it returns the material under the foot for a part or Terrain. Grass is `Enum.Material.Grass` or `Enum.Material.LeafyGrass`; every other material is hard ground. If `FootDust` already reads a different line, keep that line and list it in the proof.

## 3. The sounds

Built-in paths: wood `rbxasset://sounds/woodwood.mp3`, stone/concrete/brick `rbxasset://sounds/stone.mp3`, metal `rbxasset://sounds/metal.mp3`. Use **one** hard-ground sound for all of them: `rbxasset://sounds/woodwood.mp3` (a single wood knock, closest to clip-clop). Do not use `bfsl-minifigfoots1.mp3`: it is the old looped walking sound, not one step. Pitch 0.92 to 1.08, random each step. Grass keeps its current id and pitch.

## 4. The timing

`MoveClip` holds the cycles: walk 24 frames at 30 fps, run 18 frames at 30 fps. `MovePoseRunner` advances `runner.phase`; contact is phase 0.25 and 0.75.

| clip | right foot | left foot | interval |
| --- | --- | --- | --- |
| walk | frame 6, 0.200 s | frame 18, 0.600 s | 0.400 s |
| sprint | frame 4.5, 0.150 s | frame 13.5, 0.450 s | 0.300 s |

Frames are 0-based; add 1 if the marker counts from 1. At 30 fps the sprint marker is frame 5 and 14 (0.167 s and 0.467 s). Fire on the phase crossing in `MovePoseRunner`, not a timer. Add `MoveClip.CONTACT = { walk = {0.25, 0.75}, run = {0.25, 0.75} }` and play the step when the phase crosses a value. If the build chat uses the uploaded `HG_walk` clip, its keys are at frames 7 and 19 (1-based).

## 5. What not to touch

Locked movement, clip poses, wind, crater, HUD, and Boofy's files. Do not change walk 18, sprint 26, the walk clip id, `MovePoseRunner.turn`, `walkReverse`, or `turnAlign.RigidityEnabled`.

## 6. Proof

Print `HG_StepFrame`, `HG_StepTime`, and `HG_StepSurface` for one walk and one sprint: walk frames 6 and 18 at 0.200/0.600 s; sprint frames 5 and 14 at 0.167/0.467 s. Show one frame on grass (`Grass` or `LeafyGrass`) and one on stone (`Slate` or `Concrete`); the first prints `grass`, the second `hard`. Output must be clean.
