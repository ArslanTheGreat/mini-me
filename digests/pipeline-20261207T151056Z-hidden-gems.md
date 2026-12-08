# Pipeline report — hidden-gems

- Department: `roblox`
- Mode: live · Shield `autopilot`
- Status: **stopped** — Open Cloud returned HTTP 409: {"code":"Conflict","message":"Save failed. Server is busy and unable to process your upload request. Please try again in a couple minutes."}
- Thread topic: first playable slice
- Project: `projects/hidden-gems`
- Place file: `Hidden Gems.rbxlx`

## Stages

| Stage | Outcome |
| --- | --- |
| world | one crystal field: six veins, spawn, pickaxe pad, rim rocks, HUD |
| gameplay | server-authoritative mining, discovery, auto-equip, pickaxe ladder, DataStore |
| build | first playable slice written |
| verify | rojo: ok |
| verify | luau-analyze: ok |
| verify | luau: ok |
| verify | rojo build, luau-analyze strict on shared/tests, Mining spec all green |
| verify | rojo build + strict shared/tests + spec green |
| publish_failed | Open Cloud returned HTTP 409: {"code":"Conflict","message":"Save failed. Server is busy and unable to process your upload request. Please try again in a couple minutes."} |
| publish | Open Cloud returned HTTP 409: {"code":"Conflict","message":"Save failed. Server is busy and unable to process your upload request. Please try again in a couple minutes."} |

## What is proven

- The Rojo project builds, and pure Luau type-checks and passes its specs.

## What is NOT proven

- **The game was never played.** No Studio, no capture, no visual verdict on this host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed its manifest to `scripts/playtest/review_captures.py`.
- Fun, retention and feel cannot be checked by a compiler.
