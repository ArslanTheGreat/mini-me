# MrWonderHow Ultimate R6 Movement System — reference backup

Source: commit `778788e` in this repo, file `Ultimate R6 Movement System.rbxm`.

These files are a **backup and a reference**. They are not built, not required, and not run by
the place. Our own code lives under `projects/hidden-gems-beta/src/`.

## Files

| File | What it is |
| --- | --- |
| `Config.txt` | The real config. R6 and R15 animation ids, speeds, jump, dash, slide, wall run, swing, vault, climb. |
| `Animations.txt` | The track loader: one track per id, cached, played on a fade. |
| `Locomotion.txt` | The directional walk: Run or Walk from speed, Forward/Left/Right from input, backward = forward clip at negative playback. |
| `DirectionalTurn_R6.lua` | The hip turn: hips about Y, torso and neck counter-turn, tilt table, sprint punch, lerp. |
| `CrouchCrawl_R6.lua` | Crouch and crawl, with the lock the turn respects. |

## The R6 movement ids (from `Config.Animations.R6`)

```
WalkForward 92307926610079   WalkLeft 76537187704012    WalkRight 125882460189284
RunForward  134323491630358  RunLeft  110743909266744   RunRight  133512775543647
```

These are already copied into our loader in `src/client/HGReadout.luau` and into
`src/shared/MovementClips.luau`. The rest of the table stays here, unread by the game.

## What the turn script does, in its own terms

- `DirectionOfMovement = HumanoidRootPart.CFrame:VectorToObjectSpace(velocity) / WalkSpeed`
- `XResult = moveLocal.X * (RangeOfMotion - |moveLocal.Z| * RangeOfMotion / 2)`, `RangeOfMotion = 40`
- torso counter-turn `RangeOfMotionTorso = 80 - 40`
- the neck counter-turns again so the head stays level
- a tilt table per Walk / Sprint / Crouch leans the root
- a sprint punch adds `0.6` rad on sprint start and decays at `4.0` per second
- every value is lerped into `C0` at `LerpSpeed = 0.005`
- it skips while crawling, which is the lock our `HG_PhaseHold` has to mirror
