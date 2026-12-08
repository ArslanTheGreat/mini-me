# Pipeline report — hidden-gems

- Department: `roblox`
- Mode: live · Shield `autopilot`
- Status: **published**
- Thread topic: save safety and discovery cards
- Project: `projects/hidden-gems`
- Place file: `Hidden Gems.rbxlx`

## Stages

| Stage | Outcome |
| --- | --- |
| world | six veins, pickaxe pad, spawn, rim rocks, HUD |
| gameplay | server-authoritative mining, auto-equip, pickaxe ladder, DataStore |
| safety | refuse saves after an unreadable load; retry the load once; save policy spec |
| ui | discovery card from the shared roster; GEMS FOUND row; one toast at a time |
| verify | rojo build, strict shared/tests, both specs green |
| publish | published as version 10 |

## What is proven

- The Rojo project builds, and pure Luau type-checks and passes its specs.
- Published to the live place as version **10**.

## What is NOT proven

- **The game was never played.** No Studio, no capture, no visual verdict on this host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed its manifest to `scripts/playtest/review_captures.py`.
- Fun, retention and feel cannot be checked by a compiler.
