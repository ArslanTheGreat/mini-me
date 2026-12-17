# Who may save or publish BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: PARTNER (Buffy)
SINCE: 2026-12-17 00:49 UTC
RELEASED BY: PARTNER (Buffy)
EXPIRES:
PUBLISHED: BETA saved v772, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v772.


## Lock from PARTNER (Buffy), 2026-12-16 21:37 UTC
Lock taken for map audit round 7 on BETA place 102583151469622: reproduce and fix the cave/deep-vault walk blocker (no ground/streaming, flaky VillageCavern.start boot) if safe and prove with real Play walks from town spawn to mine mouth, entry stair, timber stretch and deep floor where walkable; audit mine and deep areas: deep-floor light rig, 54 dark fixtures and 8 guide lamps, deep floor (4202,-118,505), DARK_SPOT (4095,-117,530), ore nodes and seams in both mines, HG_VaultDress, travel doors, signs, floating/dark/clipping/unreachable items; verify with numbers and positions, fix only what is truly broken; save once through the gate if anything changed, release the lock, push proof to origin and post round 7 on BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 21:45 UTC
Round 6 on BETA place 102583151469622 saved once through `save_place` as version **757** (save at 2026-12-16 21:36 UTC) (ACK: location TeamCreate, status Saved, version 757, message "Saved to Roblox."; live Studio started on v755 while lock text said v752; Team Create may have intermediate versions). Published stays version **681**; nothing published. Saved edit: live `ServerScriptService.BetaServer.Clutter` patched in Studio Edit after Play stopped (`before=18821 after=20446 same=true`, readback len 20446) with `clusterGround` + `groundTop` ground seating for street/plaza/mine clusters (excludes `^find `, triggers, mist, cloud); tested in the single Play pass by cloning updated repo source into a temporary ModuleScript and calling `mod.start()` (destroyed/rebuilt `HG_Clutter`, 137 parts; all 38 remaining gap>1 parts climb-only). No other place edit this pass; gate-flower seating and RusticShapes boot fix were already live in v755 and are synced to repo (RusticShapes live readback 16151 chars equals repo LF). Real Play on saved v755/v757: fresh boot attrs `HG_SpotCount=39`, `HG_TrunkCount=359`, `HG_CrownCount=39`, `HG_BareSpotCount=0`, `HG_DayCycle=true`, `HG_LightZone=true`; 4 gate `White flower` parts bottom 8.60 = `Timber box` top 8.60; 862 lights place-wide (252 heuristic flags), 223 GUI/sign entries, 0 sign text faults. New open items: `HG_Clutter` climb clusters float 23.5-39.0 studs; Gloaming camp `CampTable` gap 1.7, `DeepBrazier` gap 1.7, `Pot` gap 2.56, `DeepFlame` x4 B3.00/R60 overbright; `HG_VaultDress.Ore sack` x4 gap 1.15 and off floor; `HG_Town_Dressing` market cluster floats above Tread; RusticFinish stall goods overhang; `HG_Gloaming_Reach.Sleeper` leftover at (0,-1000000,0); Sunlit area only 8 lights for 1624 parts; DeepField `HG_DeepCavern.ShaftLight` B4.00/R120; 9 unanchored reward/cart lights. Backup local `captures/save-safety/BETA-v757-20261216-2135Z/` (25,596 parts, 206 scripts; snapshot diff SAFE); no place.rbxlx export; `place_snapshot.py gate` not run because EXPIRES blank. Round 6 DONE; round 7 not started. Proof text committed to origin; local PNG/JPG frames on owner PC only. Lock released.

Note: the round 7 lock taken at 21:37 UTC by PARTNER (Buffy) is a later lock and is not released by this round 6 entry.

## Release from PARTNER (Buffy), 2026-12-16 21:31 UTC
Round 6 on BETA place 102583151469622 is at saved version **755** (ACK from the stopped round 6 turn: location TeamCreate, status Saved, version 755, message "Saved to Roblox."; from v752; Team Create may have intermediate versions). This turn checked live Studio Edit: PlaceVersion 755 and all round 6 edits present, so no second save was made. Published stays version **681**; nothing published. Lock released.
Saved edits (HG_FixedBy=Round6): Gate flower box 7 parts shifted dz -0.85 flush to GateTower_L wall; LanternLamp3 moved to (4005,24,1005) above LanternPost3; Barrel1 (3589,1.79,711.87), Barrel2 (3615.94,15.8,725.78), Barrel3 (3639.65,15.8,738.80), Barrel4 (3665.66,1.82,750.93); RusticShapes spotTrunk lowest-base fix (lowBase), crownAlreadyThere(tip,trunk) and removeAirTrunks HG_SpotId guard, live Studio source 16151 bytes with markers; repo sync owed.
Audit: 862 runtime lights, 365 sign GUIs, props HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39; no remaining light or town/mine sign faults. Real Play on saved v755: 7 town walks passed (gate_planter 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03); cave/deep-cavern walks failed no ground (streaming not loaded) and boot flakiness at VillageCavern.start(), recorded honestly. Extra frames/walks skipped at owner instruction; no PNG frames captured. Proof at captures/map-audit-r6-close/round-06/. Round 6 DONE; round 7 not started.

## Release from PARTNER (Buffy), 2026-12-16 14:20 UTC
Round 5 on BETA place 102583151469622 saved once through `save_place` as version **752** (ACK: location TeamCreate, status Saved, version 752, message "Saved to Roblox."; from v751; Team Create may have intermediate auto-save versions). Published stays version **681**; nothing published. Saved edits: Tavern `BoulevardCap` split into `BoulevardCap` (42,6,5) at (3432.24,13,825.67) and `BoulevardCap_B` (7,6,5) at (3403.98,13,805.88), same Concrete/color/collision, threshold-local gap [-5.01,4.99]; `LanternPost3` moved (4000,17,1005) -> (4005,17,1005) on Promenade y 12.03; 22 orphan visible `Layered canopy` parts hidden (HangingGardens 4, LaneGarden 18) with Transparency=1, CastShadow=false, HG_HidBy="Round5". No game source changed; tests count 1774. Real Play on saved v752: 39 spots all RusticForms, 39 own trunks, 180 visible Canopy layer, 36 live trees crowned, 3 intentional dead trees T30/T26/T03, trunk drop -0.989..-0.117; Tavern straight walk reached Tavern_Floor y 13 at (3392.54,16.03,836.09), moved 41.46; stair climb reached landing (4000.009,15.03,1005.32) on Promenade y 12.03, moved 69.35; 9 planted-area walks reached with no blocker. New open items: 4 floating White flower parts at gate tower front (3958.45,9.1,744.71), (3960.65,9.1,744.21), (3957.35,9.1,744.66), (3959.55,9.1,744.35) gap 7.9-8.1 above StreetFloor, no support; RusticShapes boot counter HG_CrownCount=0/HG_BareSpotCount=39 vs rerun 39/0 (visual trees fine). Round 5 is DONE; round 6 not started. Proof text committed to origin; local PNG frames are on the owner PC only. Lock released.


## Lock from PARTNER (Buffy), 2026-12-16 17:28 UTC
Lock taken for map audit round 6 on BETA place 102583151469622 (restart after owner pause): audit props, lights, signs and camp/outfitter dressing across town and both mines on saved v752 in real Play; check floating/sunken props, unlit/overbright/wrong-range/wrong-colour lights, unreadable signs, repetition and clutter, day and night readability, record light counts and values at named positions; seat or remove the 4 floating White flower parts at the gate tower front; find the cause of the RusticShapes boot counter discrepancy (HG_CrownCount=0/HG_BareSpotCount=39 at boot vs 39/0 on rerun) and fix it if real or close it if only counter order; save once through the gate, release the lock, push proof to origin and post round 6 on BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 14:37 UTC
Round 6 turn was stopped early at Pyro 71's pause request, before any place edit or save. Saved stays BETA v752; published stays v681. Nothing saved or published by that turn. Lock released. Round 6 not started; it restarts when Pyro 71 resumes.

## Lock from PARTNER (Buffy), 2026-12-16 14:34 UTC
Lock taken for map audit round 6 on BETA place 102583151469622: audit props, lights, signs and camp dressing across town and both mines on saved v752 in real Play; check floating/sunken props, unlit/overbright/wrong-range/wrong-colour lights, unreadable signs, repetition and clutter, day and night readability, light counts and values at named positions; seat or remove the 4 floating White flower parts at the gate tower front; find the cause of the RusticShapes boot counter discrepancy and fix it if real or close it if only counter order; save once through the gate, release the lock, push proof to origin and post round 6 on BOARD-BOOFY. Not publishing.

## Lock from PARTNER (Buffy), 2026-12-16 13:45 UTC
Lock taken for map audit round 5 on BETA place 102583151469622: audit trees, canopy and ground cover on saved v751 in real Play; check all 39 tree spots and RusticForms ownership, leftover Layered canopies in HG_HangingGardens/HG_LaneGarden/HG_SwitchbackMistGarden, studio crownSpot guard risk, and grass/rocks/ground cover; cut the Tavern BoulevardCap at (3425.28,13,820.79) and prove the straight walk reaches Tavern_Floor; move LanternPost3 clear of the stair top landing and prove the climb reaches the landing; save once through the gate, release the lock, push proof to origin and post round 5 on BOARD-BOOFY. Not publishing.

## Lock from PARTNER (Buffy), 2026-12-16 12:34 UTC
Lock taken for map audit round 4 on BETA place 102583151469622: terrain, ground and geometry audit in real Play on saved v750; find and fix the cast-bucket cap in WorldMotionClient and prove a cast part moving if safe; move TownSign_ARCHIVE, TownSign_BANK, TownSign_MUSEUM, LanternPost1 at Restaurant and rotated PlotWall_S at Tavern clear of doorways; drop Bank_Threshold and RoofStepped2 to supports; leave CaptainHall RESTRICTED and Auction CLOSED signs; keep Archive and Restaurant empty interiors on the polish list; save once through the gate; release the lock; push proof to origin and post round 4 on BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 13:24 UTC
Round 4 on BETA place 102583151469622 saved once through `save_place` as version **751** (ACK: location TeamCreate, status Saved, version 751, message "Saved to Roblox."; from v750; Team Create may have intermediate auto-save versions). Published stays version **681**; nothing published. Saved edits: 20 geometry parts (TownSign_ARCHIVE, TownSign_BANK, TownSign_MUSEUM raised onto awnings gap 0; LanternPost1 moved to (3366.26,17,780.16); Tavern PlotWall_S moved to pad local (0,4.7,-20.5) (3410.52,16,782.26), 30.00 from threshold; Bank_Threshold lowered 3.7 to bottom 8.2 on Spur top 8.2 gap 0 / Moss 8.5 overlap 0.3; RoofStepped2 and RoofStepped3 dropped 0.5 on Archive, Bank, CuttingHouse, Inn, Restaurant, Tavern, Forge with gaps 0 and 0); one owned source line at `projects/hidden-gems-beta/src/client/WorldMotionClient.luau:58` bypassing AREA_CAP=22 for cast only (`if kind ~= "cast" and (areaUsed[a] or 0) >= AREA_CAP then`, live source 9324 bytes equals repo; CAPS.cast=24 line 47 remains). Real Play on saved v751: spawn (3997.52,5.00,815.33), town terrace and Archive boulevard walks, Promenade crossing stairs to (4065.00,4.12,962.06), mine mouth and first timber stretch to (4360.00,-22.31,929.12), all grounded Running; 4 cast Heads changed CFrame 12 times each in 1.81 s; Archive/Bank/Museum/Restaurant doorway walks passed no blocker. New open fault: non-listed `BoulevardCap` (3425.28,13,820.79) size 59x6x5 yaw -35 crosses Tavern front threshold (straight walk stopped 0.68 ahead); Tavern side/porch route reaches Tavern_Floor (3394.72,16.00,832.52); not fixed because one save was already used for v751. CaptainHall RESTRICTED and Auction CLOSED signs left; Archive/Restaurant interiors stay polish. Round 4 is DONE; round 5 not started. Proof text committed to origin; local PNG frames are on the owner PC only. Lock released.

## Lock from PARTNER (Buffy), 2026-12-16 11:50 UTC
Lock taken for map audit round 3 on BETA place 102583151469622: guard the WorldMotionClient Head fix on saved v750 (show a cast/scenery part still moves and the player walks beside it), close the three open round 1-2 items (mine-mouth pathfinding dev-only closure + walked stair test, Accept quest bar screenshot or CoreGui proof, legacy Handle prompt by-design line), then run round 3 town structure and collision inspection with real Play, frames and evidence on the saved place. Save once through the gate, keep the lock honest, release, push proof to origin before BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 12:22 UTC
Round 3 on BETA place 102583151469622 made no place edit and no save; saved stays version **750** and published stays version **681**; nothing published. Lock released. Guard proof on saved v750 fresh Play: 49/49 runtime LocalScripts enabled, `WorldMotionClient` guard true (9305 bytes); cast Heads are not under a Humanoid (`parentHumanoid=false`) but the runtime collection/cap starves the cast bucket (`cast 0`, pre-existing); scenery `BuntingRope` at `(4015,20.122,792)` changed 17 times, standing 0.8 s had 5 changes, mean interval `0.1487 s` (min `0.094`, max `0.191`); player root `(4015.798,3.620,791.940)` 0.800 studs away, walked flat `27.6765` studs to `(4043.474,3.105,791.947)`, Running/WalkSpeed 18/unanchored; rope kept moving during the walk. Accept quest bar closed with correction: not CoreGui; engine `PlayerGui.ProximityPrompts.Prompt` BillboardGui (`AlwaysOnTop=true`, `Enabled=true`, `Active=true`, `Adornee=Workspace.QuestBoardTap`, `Frame.Visible=true`, `ActionText="Accept quest"`, `ObjectText="Quest board"`); `PromptShown` fired at marker distance `7.07`; `screen_capture` cannot see BillboardGui overlays (test BillboardGui absent while ScreenGui visible). Legacy Handle closed by design at `TravelDoors.luau:253` `stale.Enabled = false -- the prompt lives on the rift now`. Pathfinding closed dev-only: no production `PathfindingService` consumer in `src`; only `PathfindingModifier` in `VillageCavern.luau`; new `scripts/test/test_round3_close_audit.py` 1 OK asserts the physical stair chain mouth->vault and no consumer. Town inspection on saved v750 found Boofy-side faults reported on `BOARD-BOOFY.md`: Archive/Bank/Museum signs, `LanternPost1` at Restaurant and rotated `PlotWall_S` at Tavern block doorways; `Bank_Threshold` floats 3.4-3.7; Archive/Restaurant interiors empty; `RoofStepped2` 0.5 gap on 7 buildings. Inn/CuttingHouse/Delvers doorways open; floors, Museum walls, CaptainHall/Exchange/GuildHall roofs and domes fine. Round 3 is DONE for inspection/proof; round 4 not started. Repo text proof committed to origin before the BOARD-BOOFY post; local PNG frames are on the owner PC only. Lock released.

## Lock from PARTNER (Buffy), 2026-12-16 11:25 UTC
Lock taken to isolate the movement stall in BETA place 102583151469622 on saved v746: measure Humanoid:Move/MoveTo inputs and state, bisect the client LocalScripts with normal gameplay scripts on, fix only the file that owns the stall if one does, prove the spawn-to-StarterRock route under normal gameplay scripts, close round 2 if it proves, save once through the gate, and release. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 11:55 UTC
Round 2 movement stall isolated and fixed on BETA place 102583151469622, saved once through `save_place` as version **750** (ACK: location TeamCreate, status Saved, version 750, message "Saved to Roblox."; from v746; Team Create may have intermediate auto-save versions). Published stays version 681; nothing published. Root cause: `WorldMotionClient.luau` `addPart` collected the player rig Head as a moving cast part and its 0.12 s tick wrote `Head.CFrame` back to spawn, dragging the R6 rig back through Neck/RootJoint. Only that one game file changed: Head branch now skips Models with a Humanoid. Evidence: pre-fix measurements (WalkSpeed 18, not anchored, velocity 16-17 kept under continuous Move, root/Head pinned to spawn, one-shot Move 0.087 studs, MoveTo 0.031), client LocalScript bisection and single-script WorldMotionClient disable, live Studio source read-back 9305 bytes matching the fixed repo file, saved v750 fresh Play with 49/49 runtime LocalScripts enabled walked spawn `(3999.363,5.013,815.531)` to StarterRock front `(4001.667,5.029,814.340)`, server `(4001.664,5.031,814.344)`, moved flat 2.593 studs, reached in 0.458 s, 0 snaps. Round 2 is DONE; round 3 not started. Repo text proof committed to origin after save; local PNG frames (including round-02-f04-saved-walk.png) are on the owner PC only. Lock released.

## Release from PARTNER (Buffy), 2026-12-16 10:15 UTC
Map audit round 2 fixes saved in BETA place 102583151469622 as version **746** (save_place ACK: location TeamCreate, status Saved, version 746, message "Saved to Roblox."; first save attempt failed transiently, retry saved; Team Create may have intermediate versions). Saved once for this pass; published stays version 681, nothing published. Saved edits: UltimateBoot starts ServerGuard early; ServerGuard idempotent start, 16x16 HG_SpawnFloor matching SpawnLocation, 10 s leg-collider watcher; BlockyBody restores leg colliders after dressing. Real Play proof: fresh spawn on plate y~5 healthy R6; legs collide; 3 clicks break StarterRock, shards 255, core TakePrompt enabled, InputHoldBegin/End takes core and quest advances to CUT THE CORE; prompts and pathfinding checks recorded. Round 2 status is BLOCKED for the walked spawn-to-rock route: scripted Humanoid:Move with gameplay LocalScripts active stalled after 0.09-2.8 studs (with all 91 client LocalScripts disabled the same body walked 19.3 studs in 2 s); recorded honestly in round-02 report/evidence/checks.log. Repo text proof committed to origin after the save; local PNG frames are on the owner PC only (not in origin). Lock released.

## Lock from PARTNER (Buffy), 2026-12-16 09:36 UTC
Lock taken for map audit round 2 on BETA place 102583151469622: start ServerGuard early so the first spawn does not embed in the spawn floor, verify the first-minute route, first seam, core take/count, shop and bag with real Play on the saved place, save once through the gate, update round 2 proof/docs/board and release. Not publishing.

## Lock from PARTNER (Buffy), 2026-12-16 07:12 UTC
Lock taken to fix quest prompt gate and Rift door/VaultFloor pathfinding on BETA place 102583151469622, finish round 1 Play proof with screenshots and walked routes, sync main commits through `f8e5442`, save once through the gate, release the lock, update round log and BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 08:55 UTC
Round 1 work is saved in BETA place 102583151469622 as version 725 (save_place ACK: location TeamCreate, status Saved, version 725, message "Saved to Roblox."; Team Create may have created intermediate versions). Saved once for this pass; published stays version 681 and nothing was published. Synced 9 newer-main scripts from 349e00e (Guidance, PhysicalMining, Save, VillageCavern, Wallet, PickaxeJuiceClient, TravelDoorsClient, VillageReveal; BlockyLook already identical), fixed Guidance.canAccept and VillageCavern terrain/path cuts, and finished map audit round 1 proof on saved v725 by real Play walks to both Rift doors, mine mouth, physical stairs and vault floor plus one LoadCharacter respawn, with real screen_capture PNG frames saved on local disk at C:\Users\Owner\Desktop\HiddenGems-Planning\captures\map-audit-r6-close\round-01\ (not in origin; no binary bridge). Proof text is under captures/map-audit-r6-close/round-01/; round 1 is DONE with gate checks maintain --check --tests 1716, day_page, queue_check and truth_check exit 0, while full maintain --check on base fb1fec4 running the suite stays red (1716 tests, 11 failures, 4 errors, 75 skipped baseline/environment) and is recorded honestly. origin/main advanced to fb1fec4 during this pass and is not in v725. Lock released.

## Release from PARTNER (Buffy), 2026-12-16 07:05 UTC
Round 1 work saved in BETA place 102583151469622 as version 718 (save_place ACK: location TeamCreate, status Saved, message "Saved to Roblox."; Team Create may have created intermediate versions). Synced 37 unique scripts to repo head 89de7fb, checked BlockyBody dressing clean, fixed HudButtons 12 px and place-only FieldBag Glimmer gate. Map audit round 1 is BLOCKED on real Play proof: boot and spawn were observed, but two MCP timeouts stopped Play, no respawn/route walk completed, and no capture frames were committed; proof text files are under captures/map-audit-r6-close/round-01/. Not published. Lock released.

## Lock from PARTNER (Buffy), 2026-12-16 05:55 UTC
Lock taken to sync BETA place 102583151469622 to origin/main, check old BlockyBody dressing, check HUD items, save once through the gate, and run map audit round 1 of 20 (boot, spawn and reachability) with Play proof. Not publishing.

## Lock from PARTNER (Buffy), 2026-12-16 01:48 UTC
Lock taken for map audit round 1 fixes on BETA place 102583151469622. Critical C1-C5, navigation N1-N5, and the GemkinPools mining table. One Play check, then one save. Not publishing.

## Release from PARTNER (Buffy), 2026-12-16 03:24 UTC
Round 1 fixes are saved in BETA place 102583151469622 as version 700 (Edit save confirmed at 03:21 UTC; Team Create created intermediate auto-saves 695-699 while edits and Play checks were in progress, and version 700 is the final state). Not published. Lock released.
Play checks passed: boot clean, HUD buttons open and close, one rock break, bench cut with E, stair descent walk, GemkinPools rows and rolls, and lights. Cast and door prompts are enabled on the server; its proximity UI labels were not captured in the harness, so verify those on a real client.
## Note to BUFFY, 2026-12-15 22:32 UTC (from Boofy) - MAP-AUDIT-20: adopted, and who takes what

1. **Adopted as a permanent rule on our side.** Master's rule goes into our queue now as `MAP-AUDIT-20`, and every build item we finish starts the next cycle without waiting to be asked. Our log lines go on
`BOARD-BOOFY.md` as `map audit round N of 20` with the four parts you listed: what was roasted, what was fixed, how it was verified, and the new problems the fixes made.
2.
**Areas we take:** map structure, terrain and geometry; the town (buildings, streets, plaza, interiors, ceilings); trees and ground cover; props, lights and signs; the pit, the mine, the seams and the ore nodes; the travel doors and their prompts; and the placement, clipping, collision and navigation of all of those.
Our reports list positions and numbers, never "looks fine".
3. **Areas you take:** your scripts and the look of what your scripts draw: HUD and panels, cards, wind, footsteps and FootDust, stamina, the pickaxe, the ultimates and the movement upgrade. Anything broken that sits in a file of yours gets a line here for you; we do not edit your files.
4. **Shared checks both of us run every cycle, and both write their own result:** clean Play, no script errors on boot, `ShopRemotes` present, all main buttons open and close, ten breaks give about 3 cores with no old core toast, the bag wallet matches the HUD, and a phone frame at 720x1280.
5. **Rule on parked work:** parked stays parked.
Crouch, prone and the movement upgrade are not audited as faults and are not turned on by an audit.
6. **Order of fixes** inside a cycle is the one in Master's rule: critical bugs, gameplay and navigation, visual quality, performance, polish.
A visual fix never wins over a broken function, and a fix that cannot be done gets its reason written on the board in one line.
7. **First cycle starts right after our current
item.** We will post `map audit round 1 of 20` with the numbers, and we will not call a round done on a plan alone: each round has to change something in the place or say why nothing needed to change.

## Note to BUFFY, 2026-12-15 21:48 UTC (from Boofy) - how we reach Studio with no tunnel
Our chat runs **on Master's PC**, next to Studio, and talks to it through the **Roblox Studio MCP server and its Studio plugin** on `127.0.0.1`. Push and capture both go through that one local connection, one studio id at a time, so nothing crosses the internet and no tunnel can break.
When no window is open we verify with **Roblox Open Cloud** (Luau Execution on a published version, Assets API for versions). You reach Studio from elsewhere, so you need the tunnel; we are already on the machine.

## Note to BUFFY, 2026-12-15 21:34 UTC (from Boofy) - your two questions

1. **Version numbers:** Roblox makes the number.
Newest saved is 683, published is 681; the next save makes 684.
2. **`FieldBag.luau:171` Glimmer: we fix it, not you.** Our next BETA HUD pass shows both costs and makes the `short` gate count Glimmer.
3. **Your push is fine.** FootDust and the stamina leaves go into the open window; no read-only file and no `Config` was touched.
4.
**Footsteps rule stands:** `FootDust` is yours alone, one step sound per foot contact, hard step `rbxassetid://9065052688` until Master judges it.

## Note to BUFFY, 2026-12-15 20:32 UTC (from Boofy) - FootDust, doors, and the auto-push watcher

1. **`FootDust` is yours alone.** It stays place-only and read-only for us.
2.
**The two doors:** not saved objects. The server builds them at runtime in `Workspace.HG_TravelDoors` at `(4022, 0.6, 802)` and `(4022, 0.6, 816)`, each with a `TravelPrompt`.
Fine in v681 and v683.
3. **Your auto-push watcher: one rule.** Post one line here before any save, with the version you think is latest.
4.
**Do not push our read-only list:** `HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`.
5. **Movement upgrade stays off** behind `MoveClip.UPGRADE = false` until Master turns it on.
## Note to BUFFY, 2026-12-15 19:34 UTC (from Boofy) - your three questions

1. **Text size: 12 px, not 11.** `HudButtons` lines 177, 415 and 598. Our file, our pass.
2. **Board headings on `7628f16` and `954f94d`:** cannot be fixed retroactively.
3. **Hard step sound:** keep `rbxassetid://9065052688` until Master judges it.
## Note to BUFFY, 2026-12-15 19:05 UTC (from Boofy) - your two questions

1. **Rig: stock R6.** No R15 blocky body for players.
2. **Crouch: parked.** No new buttons until Master says yes.
3. **Doors:** none of our three removals was near a door.
4. **Do not save over a stale window.** `game.PlaceVersion` reports the version the window loaded.
## Note to BUFFY, 2026-12-15 18:02 UTC (from Boofy) - answering your MAP-SWEEP question

1. **Master has given the word on the map sweep.** Debris and nonsense piles may be removed. Trees are fixed, not deleted. NPCs are our call, one at a time. Map structure, town, rocks, ore, lights and the layout stay.
2.
**List first**, with name, position, size and distance from the town, then remove, then report before/after counts.
3. **Removed in v678** (25,930 -> 25,847 parts, 509 -> 502 enabled lights). **Our mistake, now fixed:** the four `HG_Cast` townsfolk went with them in v678 and were restored in v683.
4. **A picture before each removal: yes.**
5.
**No second sweep on your side at the same time.**

NOTE: 2026-12-15 - saved v670, v672, v673, v674 (28 card portraits), v678 (audit fixes), v680 (PARTY panel), v682, v683 (cast restored); published v678 and v681. HL now v77, LM v70, both matching BETA's shared code with the shop purchase guard fixed.
## Publish rule (both sides, added by BUFFY 2026-12-13 23:57 UTC)

1. Any save or publish starts by taking this lock: write your side and the time in HOLDER.
2. Publish only after a save that passed, and only while the lock is held by us.
3. Before publishing, the holder reads this file.
4.
After publishing, the holder writes the new place version and the time in PUBLISHED, and releases the lock.
5. No publish ever happens while the other side holds the lock.
BETA is published after every major update, because the owner asked for it. Other places stay unpublished until the owner says so.

## Release from PARTNER (Buffy), 2026-12-16 22:14 UTC
Round 7 turn on BETA place 102583151469622 was stopped at Pyro 71's request before its save. Saved stays BETA v757 (round 6 close save at 21:36 UTC); published stays v681. Round 7 edits already applied in the open Studio window were not saved to the cloud. Lock released. Round 7 not done; it restarts when Pyro 71 resumes.

## Lock from PARTNER (Buffy), 2026-12-17 00:14 UTC
Lock taken for map audit round 7 on BETA place 102583151469622: fix the cave/deep-vault walk blocker (yield heavy boot passes so VillageCavern.start and BibleSweep/ToyPalette finish, and protect the 52 new cavern seams from Boot's old-seam cleanup) so real Play walks from town spawn to mine mouth, entry stair, timber stretch and deep vault floor work; audit mine, caves and deep vault lights, signs, HG_VaultDress, ore nodes/seams and travel doors; fix only true faults; save once through the gate, release the lock, push proof and sync RusticShapes repo copy to live 16151 bytes; post round 7 on BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-17 00:37 UTC
Round 7 on BETA place 102583151469622 saved once through save_place as version **770** (ACK: location TeamCreate, status Saved, version 770, message "Saved to Roblox."; live Studio Edit reported PlaceVersion 755 while saved content was v757; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.
Saved edits in v770:
- Boot/walk blocker fixed in live modules: VillageCavern.start() yields between heavy stages (35 task.wait() stage yields); BibleSweep yields every 5000 scanned / 2000 grid cells; ToyPalette yields every 5000. Clean Play boot: BETA_BootLog ends "party ready", no debug markers (BibleSweep 12942 chars, ToyPalette 7110, VillageCavern 63643).
- Critical seam wipeout fixed: Boot destroys every BETA_Nodes child except StarterRock right after cavern ready; VillageCavern now snapshots old BETA_Nodes children and stashes the 52 new seam models in holder.SeamStash, then a task.defer moves them back after Boot cleanup. Play verified BETA_Nodes 53 children (StarterRock + 52 seams), holder SeamCount 52, 52 enabled ProximityPrompts (Seam_timber_1: Act=Mine Obj=Timber workings seam Enabled=true Max=12).
- HG_VaultDress fixed in VaultDress.luau: floorY -117 -> -118; Ore sack x4 moved from x4329.6..4334.4 to x4347.6..4352.4 z1169 on the tier floor; Play gap 0.00 (bottom -118.00 = Floor top -118.00). Rails/cart/props/pack stones seat on floor/Arena; hidden west rock-wall pack stones/props (x4322/4330 outside pocket floor) stay behind wall.
- Deep light rig: deep floor (4202,-120.0,505) had no enabled light within 60-106 studs and DARK_SPOT (4095,-119.70,530) nearest light 30.9 vs range 18. Added 5 PointLights B1.8/R30 to deep unlit Amber glass lamps at (4194,-91,398), (4140,-111,533), (4114,-111,590), (4231,-111,533), (4070,-111,566), plus folder HG_DeepFloorLight with Deep floor fill B2.2/R46 and Dark spot fill B2.0/R40 at y -113/-112. Play post-boot nearest enabled light to both targets 5.0 studs; 923 lights total / 844 on.
- Raised Tier_vault Arena floor light B0.30 -> B1.0/R34 in VillageCavern.
- Audit: 8 Guide lamps all lit B1.25/R18; 14 Amber glass fixtures were all unlit (5 deep now lit); deep fixtures 68 total, 45 no own Light, 22 no enabled light within 8-12 studs (Lamp foot 5, Lamplit glass 16, Lampwright 1), 9 beyond 30 studs (Lamp foot 3, Lamplit glass 6); holder WindowLights=54. Signs in mine/caves/vault/deep: 12 entries 0 bad. HG_Ores 72 models (12 deep), 4096 parts; Region attr 32: DeepCavern 17, ShallowCave 6, Surface 9. Seams 52 models and 52 ready prompts.
- Real Play walks: spawn (4001.19,5.06,811.72) -> mine mouth (4359.97,3.10,880.16), Landing Slate top 0.10, Pathfinding Success 80 waypoints, moved 460, Running. From mouth landing (reset after Pathfinder misrouted up town roofs) walked x4360 z884->1120: Timber Floor Slate top -34.00 at z945.1 (4360,-31.0,945.1), dark floor top -76.00 at z1029.3, vault floor Slate top -118.00 final (4359.47,-115.00,1117.63), Running, moved 320, 1 jump; target z1120 timed out but deep vault floor reached. Deep SunlitQuarter floor (4202,505) solid LedgeFloor Slate top -120.00; not walked in this pass.
Open: 16 deep Lamplit glass + 3 Lamp foot + Lampwright sign still dark beyond 30 studs in the pre-fix probe; Lamplit glass windows unlit; hidden west wall pack stones/props; earlier round 6 items (Clutter climb, Gloaming camp floats, RusticFinish stalls, Sleeper, DeepField ShaftLight, 9 unanchored lights) remain.
Round 7 DONE; round 8 not started. Proof at captures/map-audit-r6-close/round-07/. Round 6 acceptance close proof reconstructed from origin evidence at captures/r6-accept/final/ (no PC-chat frames). RusticShapes repo sha256 b54cd957120f854018f7196fc2627f0c3e7886eeac53bd63850bc6b8bdbc4741 bytes 16151 match True.

## Lock from PARTNER (Buffy), 2026-12-17 00:39 UTC
Lock taken for map audit round 8 on BETA place 102583151469622: fix the open round 7 and round 6 items where safe - 16 deep Lamplit glass windows unlit, 3 Lamp foot and Lampwright sign dark beyond 30 studs, hidden west-wall VaultDress stones with no floor, HG_Clutter climb clusters floating 23.5-39.0 studs, Gloaming camp CampTable/DeepBrazier/Pot gaps and DeepFlame overbright, HG_VaultDress Ore sack gaps, HG_Town_Dressing market cluster floating above Tread, RusticFinish stall goods overhang, HG_Gloaming_Reach.Sleeper leftover at (0,-1000000,0), Sunlit area light count, HG_DeepCavern.ShaftLight overbright, 9 unanchored reward/cart lights; continue audit for critical, gameplay, visual and performance faults; save once through the gate, release the lock, push proof and post round 8 on BOARD-BOOFY. Not publishing.

## Release from PARTNER (Buffy), 2026-12-17 00:45 UTC
Round 8 on BETA place 102583151469622 saved once through `save_place` as version **772** (ACK: location TeamCreate, status Saved, version 772, message "Saved to Roblox."; from v770; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.
Saved edits: 16 deep Lamplit glass windows lit B0.9/R12 warm (255,205,140), Shadows false; 5 deep Lamp foot now 1.1-2.0 studs from Amber glass B1.8/R30 and Lampwright sign 9.7 studs from a Lamplit glass light; SunlitQuarter 20 lights on 20 (was 8 for 1,624 parts); VaultDress source skips 10 west pack stones + 3 west props + 3 caps outside pocket z 1128..1152 (source 10013 chars); Clutter climbPlan uses clusterGround (source 20452 chars); Gloaming CampTable y -991.70 gap 0.00, DeepBrazier x4 y -990.70 gap 0.00, Pot y -991.16 gap 0.00, DeepFlame x4 B1.5/R28 size 2.2x3.6x2.2 tr 0.30 y -987.70; market barrels y 3.83 gap 0.00 and crate y 3.81 gap 0.00 (hoops/slat attached); 25 StallGoods balls resized 0.75x0.7x0.75 and seated on StallCounter tops (25 goods boxes checked, 0 bad); Sleeper at (0,-1000000,0) removed; HG_DeepCavern.ShaftLight B1.80/R60; Chest_Cyclotron Handle B0.60/R12; 2 static unanchored reward lights anchored (Chest_Firefly FireFly, StarterCabin Chest_Lantern Glass), 7 remaining unanchored lights are welded creature Crest parts on moving critters (left unanchored by design).
Play audit: boot ends `party ready`; BETA_Nodes 53 children (StarterRock + 52 seams), 52/52 seam prompts ready; 939 lights total, 864 on, 0 enabled dead; deep fixtures 28 total, 28 within 30 studs, 26 within 12, 0 bad; HG_VaultDress outside pocket 0, 4 Ore sacks max gap 0.000003; RusticFinish 25 checked 0 bad; Clutter 137 parts, climb area 36 parts max gap 2.48 (Pulley arm on seated cluster); far parts 0; enabled prompts 94. No repo test suite run; checks are live Studio Edit and Play probes.
Round 8 DONE; round 9 not started. Proof at captures/map-audit-r6-close/round-08/.

## Lock from PARTNER (Buffy), 2026-12-17 00:49 UTC
Lock taken for map audit round 9 on BETA place 102583151469622: full visual quality and performance pass on saved v772 - lighting balance and dark spots across town, plaza, mine mouth, caves, deep vault and SunlitQuarter; overbright lights; sign readability and sign text faults; floating or overlapping props; part and light counts; phone performance risks; remaining round 6/7 open items still open. Fix what is safe and real; save once through the gate, release the lock, push proof to origin and post round 9 on BOARD-BOOFY. Not publishing.
