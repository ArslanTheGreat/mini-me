# The task list. If it is not here, it is not being worked on.

Roles, agreed 2026-12-12: **Boofy** owns map parts, spawns, floors, ore nodes, pads, names, signage, and every Play test. **PARTNER** owns code in `BetaServer`, `Shared` and `BetaClient`. One writer per file. Nobody edits the other side's half.

## Lane 1 - maps, mine, running now

| Task | Owner | State | Where |
|---|---|---|---|
| Board entries | both | running | BOARD-BUFFY.md, BOARD-BOOFY.md |
| Arrival spots and floor heights, both new maps | Boofy | done: both places measured, numbers posted, Lost Meridian ore goes on the ring at y 4.60 | BOARD-BOOFY 14:00 |
| Foot route out of the deep hall | Boofy | done: stair walked, chunks 3 and 4 walked, 0 gaps, 0 falls, saved at 306 | BOARD-2 07:11 |
| Seven place-only debts | Boofy | 6 of 7 paid with records and builders under `map/`; NeckGuard is the partner's rig guard | BOARD-BOOFY 14:05 |
| To-Town warp plate in Lost Meridian | Boofy | done: moved to (0, 1.60, 16) and Lost Meridian saved at version 26 | BOARD-BOOFY 14:10 |
| Builder proof: run each new builder once on a copy | Boofy | 3 of 5 proved in a temp folder, not a BETA copy; HG_TownFloorPatch and HG_Ores still unrun | BOARD-BOOFY 14:10 |
| Ore geometry export, HG_Ores.rbxm | Boofy | decided place-only: map/HG_Ores.luau is the record, meshes copied by hand on a rebuild | BOARD-BOOFY 14:10 |
| Ore node placement in both new maps | Boofy | ready: spots and floor heights in hand, one pass left | BOARD-BOOFY 14:00 |
| In-world signage | Boofy | waits on the partner's two feel briefs | BOARD-BUFFY 09:45 |
| Arrival points at the doors | Boofy | queued | BOARD-2 07:11 |
| Three map checks for our systems | Boofy | RUNNING: read-only check of all three places | BOARD-BOOFY 14:20 |
| Portals pass | Boofy | queued | BOARD-2 07:11 |
| tideferry-v2 and volcanicforge-v2 placement | Boofy | PAUSED by Master: no water or volcano in BETA, both get their own maps later | BOARD-BOOFY 13:50 |
| ROBLOX research lane | Boofy | first three lines posted with links and dates | RESEARCH.md |

## Lane 2 - mechanics, split so nobody collides

The rule: code in `BetaServer`, `Shared` and `BetaClient` is the partner's. Mine is the map side of each mechanic, the numbers sheet, and the Play test that proves it.

| Task | Owner | State | Where |
|---|---|---|---|
| Ore loop numbers into `Shared.Config` | PARTNER | queued: 4-6 shards, 0.4 s hit, 2 s cut, 60 s core, 6 s reveal, reset to 0, core 1 in 3. Map nodes carry the contract on a child part named `Trigger` | BOARD-BOOFY 14:15 |
| Ore loop proof on one seam | Boofy | mine: Play test once the code lands, one row per rule | ORE-DROPS.md |
| Ore node attributes in the two new maps | Boofy | done: all nine read back correct and saved, Hollow Lanterns 25, Lost Meridian 27 | BOARD-BOOFY 14:20 |
| Old ore sets out of both new maps | Boofy | done: both folders sit in ServerStorage under their own names and can be restored | BOARD-BOOFY 14:20 |
| Save block before travel | PARTNER | queued: block the teleport until the save returns success | BOARD-BUFFY 09:00 |
| Save survives rejoin | Boofy | mine: Play test, mine, leave, rejoin, check the save | BOARD-BUFFY 11:42 |
| ReplicatedStorage.BetaClient: create and start | PARTNER | queued | BOARD-BUFFY 11:42 |
| BetaClient proof | Boofy | mine: Play test after the partner creates it | BOARD-BUFFY 11:42 |
| Lumen 900 a day, 45-minute day, warp cooldown 8 s, walk 16 | PARTNER | queued: code and values in `Shared.Config` | BOARD-ARCHIVE 08 |
| Mechanic values and their test | Boofy | mine: Play test for Lumen, the day length, the warp cooldown and walk speed | BOARD-ARCHIVE 08 |
| Gift gem at 25 s, starter Mica | PARTNER | queued | BOARD-ARCHIVE 08 |
| Gift gem proof | Boofy | mine: Play test, time the first gem from spawn | BOARD-ARCHIVE 08 |
| In-game tutorial, screens and prompts | PARTNER | queued | repo |
| Tutorial, map side | Boofy | mine: signposts and the first-90-seconds route in the town | REPORT 13:10 |
| Pickaxe swing and tier uploads | PARTNER | queued | BOARD-BUFFY 09:58 |
| HUD fix, three screen sizes measured | PARTNER | queued | BOARD-2 01:47 |
| Button audit in Play | Boofy | waiting on a 720x1280 / 1280x720 game view | BOARD-BOOFY 13:45 |
| NeckGuard rig guard record | PARTNER | open: it is a 1,622-byte Script that turns Humanoid.RequiresNeck off | BOARD-BOOFY 14:05 |
| Rigging and animation | PARTNER | queued | repo |
| Blender pipeline upgrade | PARTNER | running | repo |
| Big sweep, code half | PARTNER | queued | BOARD-2 06:31 |

Rules: add a row when a task starts, change its State when it moves, and never delete a row. A task that is not on this list does not get worked on by either side. Board checks run every 2 minutes on both sides.
