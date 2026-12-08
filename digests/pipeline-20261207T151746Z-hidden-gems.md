# Pipeline report — hidden-gems

- Department: `roblox`
- Mode: live · Shield `autopilot`
- Status: **published**
- Thread topic: first playable slice
- Project: `projects/hidden-gems`
- Place file: `Hidden Gems.rbxlx`

## Stages

| Stage | Outcome |
| --- | --- |
| world | one crystal field: six veins, spawn, pickaxe pad, rim rocks, HUD |
| gameplay | server-authoritative mining, discovery, auto-equip, pickaxe ladder, DataStore |
| verify | rojo build, strict pure-Luau check and Mining spec green |
| publish | published as version 7 after the Studio lock cleared |

## What is proven

- The Rojo project builds, and pure Luau type-checks and passes its specs.

## What is NOT proven

- **The game was never played.** No Studio, no capture, no visual verdict on this host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed its manifest to `scripts/playtest/review_captures.py`.
- Fun, retention and feel cannot be checked by a compiler.
