# LINT-SRC-FIXES - the game-code findings, as a copy-paste job

Source: `.tools/luau-lsp analyze --definitions=.tools/globalTypes.d.luau $(find projects/hidden-gems-beta/src -name '*.luau')`, 2026-12-14. **324 findings in `src`.** This list is the 18 that are not `TypeError`; the other 306 are almost all "Unknown require" and need a sourcemap, not an edit. `src` was not changed by the pass that wrote this page: every line below is still exactly as it reads in the repo.

## The two real risks first

| file:line | now | should become | what breaks if it stays |
| --- | --- | --- | --- |
| `client/Locomotion.luau:59` | `tracks = {}` | `local tracks = {}` | `tracks` lands in the shared global table, so a respawn or a second character overwrites the first one's table, and any other script can read or clobber it by name. This is the only module that should own it. |
| `client/Locomotion.luau:61` | `cycles = { walk = 0, run = 0 }` | `local cycles = { walk = 0, run = 0 }` | Same leak as `tracks`: the walk and run cycle counters are global, so two builds share one pair of counters and the second reset wipes the first set. |
| `server/DebugProbe.luau:209` | `and not m:FindFirstChild("HumanoidRootPart") == false` | `and m:FindFirstChild("HumanoidRootPart") ~= nil` | It works by accident: Lua reads `(not X) == false`, which is `X ~= nil`. Nobody can tell that from the line, so the next edit "fixes" it to mean the opposite and the probe silently tests the wrong rigs. |

## The rest, by rule

| rule | file:line | now | becomes | what breaks if it stays |
| --- | --- | --- | --- | --- |
| `FunctionUnused` | `client/Locomotion.luau:71` | `local function play(name: string)` | `local function _play(name: string)` | A live entry point nobody calls: it still writes `HG_MoveWanted` and `current`, so one stray call makes a second writer of the clip state - the pass 177 blend again. |
| `ImportUnused` | `client/Locomotion.luau:23` | `local MovePoseRunner = require(script.Parent:WaitForChild("MovePoseRunner"))` | `local _MovePoseRunner = require(script.Parent:WaitForChild("MovePoseRunner"))` | Nothing at run time, but it reads as if this module uses the runner it hands the clips to, and it does not. Keep the require for its wait, name it dead. |
| `FunctionUnused` | `server/TravelDoors.luau:131` | `local function corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)` | `local function _corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)` | A door-building helper nobody calls: a reader may think a door is corralled by it, and a door built without it can be walked around. |
| `LocalUnused` | `shared/HudLayout.luau:101` | `local margin = math.max(HudLayout.TALK_MARGIN, vp.short * 0.02)` | `local _margin = math.max(HudLayout.TALK_MARGIN, vp.short * 0.02)` | Nothing at run time; the talk box's margin is computed and thrown away, so a reader believes the gap is applied when it is not. |
| `LocalUnused` | `shared/Landing.luau:118` | `local Players = game:GetService("Players")` | `local _Players = game:GetService("Players")` | Nothing at run time; a service fetched and never used hides that this module never reads a player directly. |
| `LocalUnused` | `client/MovePoseRunner.luau:471` | `local running = speed > MovePose.WALK_SPEED + 1` | `local _running = speed > MovePose.WALK_SPEED + 1` | Nothing at run time; the run test is computed and dropped, so the code reads as if it branches on it. |
| `LocalUnused` | `client/QualityClient.luau:7` | `local Lighting = game:GetService("Lighting")` | `local _Lighting = game:GetService("Lighting")` | Nothing at run time; it looks like this client still writes Lighting, which `test_lighting_writers` forbids. Name it dead so the guard is not read as a lie. |
| `LocalUnused` | `shared/RusticShapes.luau:31` | `local TRUNK_RADIUS = 8` | `local _TRUNK_RADIUS = 8` | A crown radius nothing reads: a reader trusts 8 while the crowns are placed by another number, which is how the crown count went unproven. |
| `LocalUnused` | `shared/RusticShapes.luau:342` | `local crowned, uncrowned = 0, 0` | `local _crowned, _uncrowned = 0, 0` | The crown counters are dead, so no crown number can be right - the withdrawn 37/2 line came from counting outside the module that owns the count. |
| `LocalUnused` | `shared/RusticShapes.luau:371` | `local treed, bare, treedNames, bareNames = crownSpots()` | `local treed, bare, _treedNames, bareNames = crownSpots()` | The bare names are collected and dropped, so the print that names a bare spot cannot run. |
| `LocalUnused` | `server/CreatureLife.luau:506` | `local player, distance = nearestPlayer(cap.part.Position)` | `local _player, distance = nearestPlayer(cap.part.Position)` | Nothing at run time; the nearest player is found and not used, which reads as if the creature reacts to that player. |
| `LocalShadow` | `server/MineLife.luau:585` | `local hand = ch and (ch:FindFirstChild("RightHand") or ch:FindFirstChild("Right Arm") or ch:FindFirstChild("HumanoidRootPart"))` | `local handPart = ch and (ch:FindFirstChild("RightHand") or ch:FindFirstChild("Right Arm") or ch:FindFirstChild("HumanoidRootPart"))`, and line 586 reads `local spot = handPart and (handPart :: BasePart).Position or Vector3.new()` | `hand` hides the `hand` from line 565, so a later edit to the first one changes nothing here and the swing keeps landing from the old part. |
| `LocalShadow` | `server/SeamWalk.luau:94` | `local gap = SeamWalk.clearance(cx, cz, seams)` | `local clear = SeamWalk.clearance(cx, cz, seams)`, with lines 95 and 96 reading `clear` | `gap` hides the `gap` from line 64, so the neighbour loop shadows the walk's own gap and a reader cannot tell which one a change touches. |
| `ImplicitReturn` | `server/RusticFinish.luau:228` | `print(string.format("[Finish] climb joins: ...", braces, feet, corners, plankEnds, roofs))` | the same `print`, then `return` on the next line | `climb` falls off its end with no value on the early path, so a caller that checks the result gets `nil` and reads it as a failure. |
| `ImplicitReturn` | `server/GirlCards.luau:560` | `Cards.table()` | `Cards.table()`, then `return` on the next line | `start` falls off its end with no value on one path and a value on the other, so a caller cannot branch on it. |

That is the 18. The 306 `TypeError` stay open until a `sourcemap.json` is built, because every one of them is a `require` the linter cannot follow.
