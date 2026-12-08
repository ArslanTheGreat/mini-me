# Pipeline report — hidden-gems

- Department: `roblox`
- Mode: live · Shield `autopilot`
- Status: **published**
- Thread topic: HUD safe area and final polish
- Project: `projects/hidden-gems`
- Place file: `Hidden Gems.rbxlx`

## Stages

| Stage | Outcome |
| --- | --- |
| ui | respect the topbar/safe area; hint and toast fit narrow viewports |
| persistence | one auto-equip policy shared by load and first discovery |
| verify | rojo build, strict shared/tests, three specs green |
| publish | published as version 12 |

## What is proven

- The Rojo project builds, and pure Luau type-checks and passes its specs.
- Published to the live place as version **12**.

## What is NOT proven

- **The game was never played.** No Studio, no capture, no visual verdict on this host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed its manifest to `scripts/playtest/review_captures.py`.
- Fun, retention and feel cannot be checked by a compiler.
