# Pipeline report — hidden-gems

- Department: `roblox`
- Mode: live · Shield `autopilot`
- Status: **published**
- Thread topic: persistence seam and safer events
- Project: `projects/hidden-gems`
- Place file: `Hidden Gems.rbxlx`

## Stages

| Stage | Outcome |
| --- | --- |
| persistence | load/save moved behind an injected store; failed read writes nothing; fake-store spec |
| events | one packed discovery event; leave-during-load guard; one collection scan |
| verify | rojo build, strict shared/tests, three specs green |
| publish | published as version 11 |

## What is proven

- The Rojo project builds, and pure Luau type-checks and passes its specs.
- Published to the live place as version **11**.

## What is NOT proven

- **The game was never played.** No Studio, no capture, no visual verdict on this host. Run `scripts/playtest/run_playtest.ps1` on the Windows machine, then feed its manifest to `scripts/playtest/review_captures.py`.
- Fun, retention and feel cannot be checked by a compiler.
