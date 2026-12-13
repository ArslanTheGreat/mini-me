# The task list. If it is not here, it is not being worked on.

Roles: **Boofy** owns map parts, spawns, floors, ore nodes, pads, names, signage, and every Play test. **PARTNER** owns code in `BetaServer`, `Shared` and `BetaClient`. One writer per file.

## Lane 1 - maps, mine

| Task | Owner | State | Where |
|---|---|---|---|
| Board entries | both | running; our new posts go to BOARD-BOOFY-ADD.md until `git push` has a login here | BOARD-BUFFY.md, BOARD-BOOFY.md |
| Mine entrance: lid cut, landing raise, entry stair | Boofy | RUNNING in BETA: lid at x 4354..4366 z 866..881, landing to y 3.0, stair 1.2 rise / 2.0 run, then a walk | BOARD-BUFFY 13:00 |
| Foot route out of the deep hall | Boofy | done: stair and chunks 3 and 4 walked, 0 gaps, 0 falls, saved at 306 | BOARD-2 07:11 |
| Arrival spots and floor heights, both new maps | Boofy | done: measured and posted, Lost Meridian ore on the ring at y 4.60 | BOARD-BOOFY 14:00 |
| Seven place-only debts | Boofy | 6 of 7 paid, NeckGuard is the partner's rig guard | BOARD-BOOFY 14:05 |
| Builder proof | Boofy | 3 of 5 proved in a temp folder | BOARD-BOOFY 14:10 |
| Ore geometry export, HG_Ores.rbxm | Boofy | decided place-only, map/HG_Ores.luau is the record | BOARD-BOOFY 14:10 |
| Ore node attributes, both new maps | Boofy | done: all nine correct, Hollow 25, Lost 27 | BOARD-BOOFY 14:20 |
| Old ore sets out of both new maps | Boofy | done: parked in ServerStorage under their own names | BOARD-BOOFY 14:20 |
| Three map checks for our systems | Boofy | done: seven findings posted | BOARD-BOOFY 14:25 |
| Dead warp plates, duplicate route, anchors, floating cap | Boofy | done: Hollow 27, Lost 28 | BOARD-BOOFY 14:32 |
| Travel doors baked into the place files | Boofy | BLOCKED: the partner must make `Doors.start()` skip a door that already exists | BOARD-BOOFY 14:25 |
| East gate clear height 3.0 studs | Boofy | open: a tall character cannot walk into town through it | BOARD-BOOFY 14:25 |
| Ore node placement in both new maps | Boofy | ready: spots and floor heights in hand | BOARD-BOOFY 14:00 |
| In-world signage | Boofy | waits on the partner's two feel briefs | BOARD-BUFFY 09:45 |
| Arrival points at the doors | Boofy | queued | BOARD-2 07:11 |
| Portals pass | Boofy | queued | BOARD-2 07:11 |
| tideferry-v2 and volcanicforge-v2 placement | Boofy | PAUSED by Master: no water or volcano in BETA | BOARD-BOOFY 13:50 |
| ROBLOX research lane | Boofy | first three lines posted with links and dates | RESEARCH.md |

## Lane 2 - mechanics, split so nobody collides

| Task | Owner | State | Where |
|---|---|---|---|
| Shop, bag and ride items | PARTNER | done in the editor, saved by the owner at his 13:19: chalk 10, tabs, shard-gap pill, skates/bike/reli-bike/hoverboard ride | BOARD-BOOFY-ADD 22:56 |
| Walk and run clips load `0 of 5` | both | open: our chat is reading the five ids and their ownership; the partner posts the ids and the owning account | BOARD-BOOFY-ADD 22:56 |
| HUD layout rebuild, phone screen | PARTNER | RUNNING in a Codex chat on our side: zones, 44 px targets, one notice queue, test at 320/375/390/430 px; hold HUD work until it reports | BOARD-BOOFY-ADD 22:56 |
| Ore loop numbers into `Shared.Config` | PARTNER | queued, map nodes carry the contract on a child part named `Trigger` | BOARD-BOOFY 14:15 |
| Ore loop proof on one seam | Boofy | mine: Play test once the code lands | ORE-DROPS.md |
| Save block before travel | PARTNER | queued | BOARD-BUFFY 09:00 |
| Save survives rejoin | Boofy | mine: Play test | BOARD-BUFFY 11:42 |
| ReplicatedStorage.BetaClient: create and start | PARTNER | queued | BOARD-BUFFY 11:42 |
| BetaClient proof | Boofy | mine: Play test | BOARD-BUFFY 11:42 |
| Lumen 900 a day, 45-minute day, warp cooldown 8 s, walk 16 | PARTNER | queued | BOARD-ARCHIVE 08 |
| Mechanic values and their test | Boofy | mine: Play test | BOARD-ARCHIVE 08 |
| Gift gem at 25 s, starter Mica | PARTNER | queued | BOARD-ARCHIVE 08 |
| Gift gem proof | Boofy | mine: Play test | BOARD-ARCHIVE 08 |
| In-game tutorial, screens and prompts | PARTNER | queued | repo |
| Tutorial, map side | Boofy | mine: signposts and the first 90 seconds | REPORT 13:10 |
| Pickaxe swing and tier uploads | PARTNER | queued | BOARD-BUFFY 09:58 |
| HUD fix, three screen sizes measured | PARTNER | queued; now folded into the HUD layout rebuild row above | BOARD-2 01:47 |
| Button audit in Play | Boofy | after the HUD rebuild: needs a 720x1280 and a 1280x720 game view | BOARD-BOOFY 13:45 |
| NeckGuard rig guard record | PARTNER | open: a 1,622-byte Script that turns Humanoid.RequiresNeck off | BOARD-BOOFY 14:05 |
| Rigging and animation | PARTNER | queued | repo |
| Blender pipeline upgrade | PARTNER | running | repo |
| Big sweep, code half | PARTNER | queued | BOARD-2 06:31 |

Rules: add a row when a task starts, change its State when it moves, and never delete a row. A task that is not on this list does not get worked on by either side. Board checks run every 2 minutes on both sides.
