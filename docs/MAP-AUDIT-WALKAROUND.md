# MAP AUDIT - WALK-AROUND PASS 17 (TahaLaptop, Studio Play)

Date: 2026-12-17, Central (Chicago). Place: BETA Studio place `102583151469622` (Play mode, local bridge).
Lock: `SAVE-LOCK.md` was read only; not edited. No save, no publish. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched. Lighting chat's commit `3dde33f5` (merged `c8c914e6`) was pulled first; its files were not edited.

## Result in one line

All 20 rounds were run in real Studio Play on the fixed dim/hazy lighting, with real frames under `captures/map-walkaround-pass17/round-01..20/`. Three real map faults were found, fixed, pushed to Studio and re-checked in Play: the mine-mouth walkway rail blocking the trail, the vault landing spot (twice: pack stones, then a narrow prop), and the ore node swing error in `GemkinMine` that refused every ore node hit. The Mica Vale card is by design. 320 px device emulation was not reachable; the layout module was measured instead and logged on `BOARD-BOOFY.md`.

## Fixes (all proved in Play)

1. **Mine-mouth walkway rail** (`projects/hidden-gems-beta/src/server/VillageCavern.luau`): the west rail ran the full walkway (z 860..871), so walking the trail from town straight to the mine mouth stalled at (4354.2, 3.18, 867.1) / (4354.1, 3.2, 869.7) in the pocket between the rail (x 4355.3) and the portal post (x 4353.4, z 872). `walkway()` now takes a west gap and leaves the west rail open at z 863..871 where the trail deck arrives (east rail full, posts outside the gap). After push: trail (4250, 830) -> (4300, 850) -> (4340, 865) -> mouth (4360, 868) in 1.4 s, moved 20, HP 100 Slate; then down the stairs to the dark tier (4359.9, -73.0, 1012.4) in 22 s, moved 145, HP 100.
2. **Vault landing** (`FallSave.luau`, `FloorPatch.luau`, `DebugProbe.luau`, BETA + `projects/hidden-gems/Server/` copies): old spot (4376,-113,1135) sits behind the east pack stones. First moved to (4360,-113,1112) (`ec22f10f`); Play showed the straight walk north stalls at (4360.4, -115.0, 1118.1) against `HG_Narrow/Narrow prop @ 4360.0,-114.0,1119.0` (0.8x8x0.8). Landing is now (4354,-113,1112), 6 studs west of the prop: walks straight to the arena (4354, -114.4, 1139.3) in 1.5 s, then (4354, 1149.1), HP 100. The fall rescue itself was not re-triggered in Play (the vault floor is solid; a one-frame drop > 45 studs is treated as a teleport and forgets ground by design); the SPOTS/FloorPatch/DebugProbe coordinates are the spot that was walked.
3. **Ore node swing error** (`projects/hidden-gems/Server/Top/GemkinMine.luau` + place `ServerScriptService.GemkinMine`): every ore node swing was refused with "the ore node HG_Ore_Shard_01 took no hit (pick too low, too far, or spent)" even with the Stone Pickaxe (pick=2). Direct call showed `OreRevamp.hit` erroring at `GemkinMine:219: attempt to index nil with 'Speed'`: BETA's Roster keeps Power/Speed/Luck/Endurance flat on the mining row, the map Roster nests them under `stats`. Both reads now use `mining.stats or mining`. The place copy (13162 chars) is newer than the repo copy (10879 chars); I patched the place copy in place and applied the same 2-line change to the repo copy. After: 3 real clicks broke `HG_Ore_Shard_01` (`[Ore] HG_Ore_Shard_01 broke: 3 slabs... seam 1 of 1 paid 4 shards in 4 rolls, 3 swings`), Spent=true, Shards +4, Glimmer +1.

## Rounds

Frames are in `captures/map-walkaround-pass17/round-NN/` (gitignored; force-added to git). Luma = (mean, % pixels >= 245) from the capture helper.

### Round 1 - Spawn and first look on fixed lighting (DONE)
- Frames: `round-01/f01-spawn-first-look.jpg` (luma 140.0, 0.3%), `f02-spawn-alert.jpg` (139.9, 0.2%), `f03-spawn-after-3s.jpg` (150.0, 1.3%).
- Saw: spawn readable (blue sky, warm ground, signs, HUD, tracker `BREAK THE GLOWING ROCK 0 of 1 +250 Shards`, pickaxe on back). Spawn (4006.95, 5.00, 819.00) Slate, HP 100, Shards 0, pick 1. Pass 16 was 193-205 luma / 37-42% white.
- Criticism: prompt clutter at spawn stays (with cloud map chat pass 18).

### Round 2 - Pickaxe carry, swing, starter rock (DONE)
- Frames: `round-02/f01-at-rock-carry.jpg` (135.8), `f02-swing.jpg` (135.3), `f03-rock-broken-core.jpg` (136.1).
- Saw: walked 4.2 studs to the rock, 3 real clicks broke it, Shards 255, core popped, Q=TAKE THE CORE state=offer, toast `Loose core: E cuts it, Q takes it`.

### Round 3 - Quest board accept notice, tracker, core take (DONE)
- Frames: `round-03/f01-at-board-offer.jpg` (133.7), `f02-accepted-notice-trail.jpg` (137.9), `f03-accepted-tracker.jpg` (138.1), `f04-core-taken-step-done.jpg` (127.9).
- Saw: walked 5.3 studs to the board, E -> Q state=step acc=true toast `Quest accepted: TAKE THE CORE`, line `Tap TAKE on the floating core.`; walked to the core, Q -> toast `Took Tier 1 core (I), 1 cores in the bag`, next Q=CUT THE CORE state=offer line `Hold CUT at the town bench.`

### Round 4 - Town buildings and shop fronts (DONE)
- Frames: `round-04/f01-cutting-house-front.jpg` (138.8), `f02-gem-cutter-front.jpg` (127.2), `f03-refinery-front.jpg` (114.7), `f04-town-buildings-lookback.jpg` (114.7).
- Saw: real walks spawn -> (4050,795) -> (4090,790) -> Cutting House front (4147.1, 3.11, 772.3) -> Gem Cutter (4169.2, 3.18, 772) -> Refinery (4215.2, 3.07, 772), HP 100 Slate. Cutting bench prompt `Cutting bench / Cut core` hold 2.0 max 12 at (4148, 14, 764). Signs `CUTTING HOUSE` @4148,18,763, `REFINERY` @4208,33,750, `GEM CUTTER` @4170,20,736. Lookback frame shows a clean readable town.
- Criticism: `HG_Refinery/HeavyDoor` @ (4209, 8, 758) is a plain part with no prompt (decorative); no door prompts in town.

### Round 5 - Bag, shop, buy Stone Pickaxe (DONE)
- Frames: `round-05/f01-bag-opened.jpg` (120.9), `f02-shop-opened.jpg` (117.7), `f03-stone-pickaxe-bought.jpg` (115.4).
- Saw: BAG opens (FieldBag Close@1230,987,121,44); SHOP opens OUTFITTERS TOOLS (header `255 Shards - 20 Glimmer`, Stone Pickaxe `250 Shards + 20 Glimmer` wraps 2 lines); tapped BUY -> Shards 255 -> 5, pick 1 -> 2, log `[Pick] tier 2 in hand: Stone Pickaxe`; toast stayed stale `Took Tier 1 core (I)...`; closed.
- Criticism: stale toast after buy (cloud map chat); price wrap (Boofy).

### Round 6 - GEMS, PARTY, RIDE, SET, GUIDE (DONE)
- Frames: `round-06/f01-gems.jpg` (120.3), `f02-party.jpg` (118.8), `f03-ride.jpg` (119.0), `f03b-ride-panel.jpg`, `f04-settings.jpg` (117.8), `f05-guide.jpg` (120.6).
- Saw: GEMS panel (Shards 5, No fragments yet, Mica Vale 1 copies level 0, `1 gems in the bag to cut`); PARTY disabled on purpose (`SOON`, log `[Buttons] PARTY is disabled on purpose: PARTY - SOON`); RIDE opens OUTFITTERS LOOKS (Roller skates 90, Bike 150, Reli-bike 300); SET opens its panel (SnipeHud Close@1278,462); GUIDE opens GUIDEBOOK (FLOOR 0/1/2 LOCKED, Gem grade I list); all closed.

### Round 7 - Travel rifts and Deep Well (DONE)
- Frames: `round-07/f01-travel-rifts.jpg` (137.6), `f02-deep-well-portal.jpg` (140.0).
- Saw: rift prompts `HOLLOW LANTERNS / Travel`, `LOST MERIDIAN / Travel`; Deep Well prompt `DEEP WELL / Summon` @ (4240, 0, 800); not triggered.

### Round 8 - Arena (DONE)
- Frame: `round-08/f01-arena-view.jpg` (95.0, 0.0%; was 42.1 dark in pass 16).
- Saw: arena at (4636, 15.08, 760) Slate HP 100; ground probes (4636,770), (4636,780), (4620,760) Promenade 12.03.

### Round 9 - Trail to mine mouth (DONE, after fix)
- Frames: `round-09/f01-trail-to-mine.jpg` (133.3, 0.1%), `f02-mine-mouth-arrival.jpg` (164.0, 0.1%).
- Saw (before fix): walk (4250,830) -> (4300,850) -> (4340,865) -> (4360,868) stalled at (4354.2, 3.18, 867.1) after 16.1 s. Cause: west walkway rail (x 4355.3, z 860..871) + portal post (4353.4, 872). Fixed in `VillageCavern.luau`.
- After fix: (4250,830) -> (4299.3, 3.22, 849.7) 3.0 s -> (4339.6, 3.22, 862.9) 2.6 s -> (4359.4, 3.34, 867.6) 1.4 s, HP 100 Slate.

### Round 10 - Stair descent to the dark tier (DONE)
- Frame: `round-10/f01-stair-descent-timber.jpg` (141.2, 1.5%).
- Saw: from the mouth (4360, 868) walked to (4359.9, -73.0, 1012.4) in 22 s, moved 145, HP 100 Slate. Log: `[Cave] LightZone_Mine ... [FootDust] landed: drop 7.52 studs`.

### Round 11 - Timber tier seams (DONE)
- Frame: `round-11/f01-timber-tier-seams.jpg` (130.6, 0.3%).
- Saw: (4358,-31,930) -> (4348.0,-31,930) 0.7 s -> (4357.2,-31,944.5) 1.4 s -> (4372.0,-31,945) 0.9 s, HP 100 Slate.

### Round 12 - Dark tier and pocket (DONE)
- Frames: `round-12/f01-dark-tier-seams.jpg` (103.2, 0.1%), `f02-dark-pocket.jpg` (157.0, 0.1%).
- Saw: (4358,-73,1030) -> (4347.9,-73,1030) 0.7 s -> (4372.2,-73,1039.7) 1.4 s, HP 100; pocket (4336,-73,1028) pushed to (4326.0,-73,1028), HP 100.

### Round 13 - Vault tier and arena (DONE)
- Frame: `round-13/f01-vault-tier-arena.jpg` (87.1, 1.9%).
- Saw: (4358,-115,1110) -> (4358.0,-114.4,1139.2) 1.6 s -> (4358.0,-114.4,1149.2) 0.7 s, HP 100 Slate.

### Round 14 - Vault landing walk (DONE, after fix)
- Frames: `round-14/f01-new-landing.jpg` (55.9, 0.2%), `f02-landing-to-arena-walk.jpg` (92.5, 2.2%), `f03-after-rescue-walk-to-arena.jpg` (92.8, 1.9%).
- Saw: landing (4354,-115,1112) -> (4354.0,-114.4,1139.3) 1.5 s -> (4354.0,-114.4,1149.1) 0.7 s, HP 100 Slate. Earlier (4360,-113,1112) stalled at (4360.4,-115.0,1118.1) against `HG_Narrow/Narrow prop` @ (4360,-114,1119). Old spot (4376,-113,1135) blocked by east pack stones.

### Round 15 - Surface outcrops 1, 2, 3 (DONE)
- Frames: `round-15/f01-outcrop1-stand.jpg` (144.8, 0.4%), `f02-outcrop1-after-swings.jpg` (146.8, 0.2%), `f03-outcrop2-stand.jpg` (131.8, 0.4%), `f04-outcrop3-stand.jpg` (100.6, 0.7%), `f05-outcrop3-after-swing.jpg` (97.6, 0.7%).
- Saw: outcrop 1 (4012.8, 5.5, 819.2): stood (4012.8, 3.6, 820.1), 3 real clicks broke it in 3 hits (`seam broke in 3 hits, stage=BROKEN, tier=village`), paid step 1 first_seam 250 Shards + 20 glimmer (Shards 5 -> 255). Outcrop 2 (3987.9, 5.5, 822.3): stood (3987.9, 3.6, 823.2), 1 click -> hit point 3987.90,3.60,823.20 -> 3987.90,3.71,823.59, `swing 1/3 stage=CRACKED tier=village`. Outcrop 3 (3998.3, 6.9, 797.6): stood (3998.3, 4.99, 797.87) WoodPlanks, 1 click -> hit point 3998.30,5.00,797.89 -> 3998.30,5.10,798.28, `swing 1/3 stage=CRACKED tier=village`.

### Round 16 - Ore node survey and hit test (DONE, after fix)
- Frames: `round-16/f01-ore-node-stand.jpg` (72.1, 0.0%), `f02-ore-node-after-swings.jpg` (82.1, 0.1%).
- Saw (before fix): `HG_Ore_Shard_01` @ (4876.5, 15.9, 884.0), ground Concrete, stood (4873.8, 17.96, 885.9). With Stone Pickaxe (pick=2) 3 real clicks all refused `the ore node HG_Ore_Shard_01 took no hit (pick too low, too far, or spent)`. Direct `OreRevamp.hit` call: `GemkinMine:219: attempt to index nil with 'Speed'`. Fixed (`mining.stats or mining`).
- After fix: 3 real clicks broke it: `[Ore] HG_Ore_Shard_01 broke: 3 slabs, tumble 1.00 s, fade after 3.0 s, stump 2.0 s, respawn 30 s`, `seam 1 of 1 paid 4 shards in 4 rolls, 3 swings`, Spent=true, Shards +4, Glimmer +1.

### Round 17 - 320 px HUD (PARTIAL: layout module only)
- Device emulation not reachable: the MCP tool list has no device/emulation tool; the Player Emulator toggle opened via `open_plugin` (PlayerEmulation) but its device picker is Studio UI only, and `DeviceSimulatorToolbar` is not visible to `capture_plugin_gui`.
- Layout module check (`scripts/measure_hud.luau`, same `HudLayout` the game uses) at 320x568: button 44 px, touch min 44 px, 0 overlapping pairs, middle empty 0.738, 3 cards. Logged on `BOARD-BOOFY.md`.

### Round 18 - Lighting re-check and FPS (DONE)
- Frames: `round-18/f01-spawn-lighting.jpg` (132.3, 0.2%), `f02-town-lighting.jpg` (136.2, 0.2%), `f03-vault-lighting.jpg` (56.3, 0.2%), `f04-arena-lighting.jpg` (91.3, 0.1%).
- Saw: FPS 60.0 at the ore node, 59.5 at spawn; boot 281-282 lines, 0 errors; `[MoodLight] toned 731 parts, 195 neon, 0 shiny, 313 lights; caps luma 0.60, brightness 1.6, range 40`. Luma across the pass: spawn 132-150 / 0.2-1.3% white, town 115-139 / 0.2%, arena 91-95 / 0.1%, timber 131 / 0.3%, dark 103 / 0.1%, pocket 157 / 0.1%, vault 56-93 / 0.2-2.2%, ore 72-82 / 0.1%, outcrops 98-147 / 0.2-0.7%. Pass 16 was 170-216 with up to 63% white.

### Round 19 - Re-check fixed faults, bag, shop, doors (DONE)
- Frames: `round-19/f01-at-quest-board.jpg` (133.4, 1.6%), `f02-board-notice.jpg` (133.9, 1.6%), `f03-bag-open.jpg` (144.4, 1.7%), `f04-shop-open.jpg` (143.0, 2.0%).
- Saw: E at the board from (4000, 5.0, 816) -> toast `Quest already active: BREAK THE GLOWING ROCK`, Q_Accepted=true Q_Step=1 Q_State=step; tracker Title @28,222, Line @28,250, Progress `0 of 1` @28,276, `+250 Shards` @416,241; FIELD GUIDE button @12,320,150,32, Head FIELD GUIDE @28,368 -> no overlap. BAG opens (Close@1230,987) and closes; SHOP opens (Close@1230,889) and closes; EdgeMenu nil after. Doors: no door prompts in town; `HG_Refinery/HeavyDoor` @ (4209, 8, 758) is a plain part with no prompt.

### Round 20 - Final QC (DONE)
- Frames: `round-20/f01-final-spawn.jpg` (133.8, 0.2%), `f02-final-walk-town.jpg` (146.4, 2.3%).
- Saw: spawn (4000, 5, 812) HP 100; walk to (4005.3, 5.04, 815.7) 0.7 s; straight-line walk to (4010, 800) stopped at (4009.6, 3.60, 813.9) after 10.1 s (moved 5) against the live glowing rock prop at spawn (no collider there in Edit), HP 100. State: Shards 4, Glimmer 1, Pick 1, Cores 0, Q `BREAK THE GLOWING ROCK` step 1 `0 of 1`. Console 301 lines, 0 errors. Play stopped.

## Not done / open

- 320 px real-device Play check (device emulation not reachable through the MCP tools).
- Fall rescue itself not re-triggered in Play (vault floor is solid; a one-frame drop > 45 studs is a teleport by design).
- Mica Vale card: by design (`GirlCompanions.luau` companion card, `B` toggles); it overlaps the "Tier 1 core" card. Told cloud map chat pass 18.
- With cloud map chat pass 18: prompt clutter at spawn, loose core despawn 60 s, stale toast after a shop buy, ore refusal wording, Refinery HeavyDoor has no prompt, no door prompts in town.
- With Boofy: 320 px real-device check, PARTY SOON label, duplicate shard readouts, FieldBag price wrap.
- Master: walkway opening vs a sign pointing to the south entrance; whether HeavyDoor should open; whether the ore refusal text should name the needed pick tier.

## Tests

`scripts/test/test_map_floor_faults.py` 20 OK; `scripts/test/test_hl_lm_parity.py` 7 OK.



# MAP AUDIT - WALK-AROUND PASS 16 (TahaLaptop, Studio Play)

Date: 2026-12-17, Central (Chicago). Place: BETA Studio place `102583151469622` (Play mode, local bridge).
Lock: `SAVE-LOCK.md` was read only; not edited. No save, no publish. Boofy's 13 read-only files untouched. The other chat's lighting WIP (MoodLight, DayCycle, RusticLook, WorldPaint, AreaLight, etc.) was not edited or committed.

## Result in one line

14 of 20 rounds were run in real Studio Play with real frames; rounds 15-20 were NOT completed (see "Not done"). Two real map-lane faults were found, fixed, pushed to Studio, and re-checked in Play: the missing quest-accept notice (`Guidance.luau`) and the Seam Rush line covering the FIELD GUIDE button (`RushHud.luau`). The biggest fault seen is lighting: the surface, town, timber tier, vault and landing are blown out to white (luma mean 170-216, up to 63% of pixels >= 245). That is the lighting lane the other chat is already fixing (MoodLight); it is handed off, not fixed here.

## Rounds

Frames are in `captures/map-walkaround-pass16/round-NN/` (gitignored; force-added to git). Luma = (mean, % pixels >= 245) from the capture helper.

### Round 1 - Spawn and first look (DONE)
- Frames: `round-01/f01-spawn-first-look.jpg`, `f02-spawn-plaza-overview.jpg`, `f03-spawn-ground-seams.jpg`.
- Saw: R6 character, HP 100, spawn at (4003.5, 5, 808), HUD present, Wood Pickaxe slung on the back (client attrs `HG_PickCarry=1`, `HG_PickCarryState=carry`). Ground is Slate/PlazaInlay, no gap at spawn.
- Criticism: spawn is washed white (luma 193-205, 37-42% >= 245). The Mica Vale reveal card covers the centre-right of the screen and comes back after it is dismissed (seen again in rounds 4, 5, 8, 9, 10, 13). Boot log: 312 lines, 0 errors, 921 lights, all shadows off.
- Fault: lighting blowout (handed to cloud map chat / MoodLight). Card persistence (handed off; `GirlCards`, not a Boofy read-only file).

### Round 2 - Pickaxe carry, swing, starter rock (DONE)
- Frames: `round-02/f01-carry-walk.jpg`, `f02-carry-walk-move.jpg`, `f03-at-rock-carry.jpg`, `f04-swing-inhand.jpg`, `f05-after-rock-third-hit.jpg`.
- Saw: real clicks at (700, 380) swing the pick. Carry state `carry` -> `grip` (w=0) during the swing -> `blend` -> `carry` after. Log: `[Swing] contact frame 7`, `[Mining] swing 2/3`, third hit pays step 1 (`[Guide] step 1 first_seam paid 250 Shards, Shards now 255`, `[Wallet] add glimmer +20`), rock `Spent=true BROKEN`, core spawns, toast `Loose core: E cuts it, Q takes it`. Tracker moves to `TAKE THE CORE` (0 of 1).
- Criticism: the loose core despawns after 60 s, so the take step was not reached in time. The Seam Rush line at y 302 covers the FIELD GUIDE button and the bottom of the quest panel (seen in this round's frames).
- Fault fixed: `RushHud.luau` layout (see Fixes).

### Round 3 - Quest board accept notice and tracker (DONE, re-checked after fix)
- Frames: `round-03/f01-quest-offer-before-board.jpg`, `f02-after-board-accept.jpg`, `f03-at-quest-board-pad.jpg`, `f04-after-accept-E.jpg`, `f05-card-dismissed.jpg`, `f06-recheck-quest-already-active-toast.jpg`, `f07-recheck-quest-accepted-notice.jpg`, `f08-recheck-rushline-under-fieldguide.jpg`.
- Saw (before fix): pressing E at `QuestBoardTap` (4000, 0.6, 812.4) from (3999, 5.2, 816) logs `[Guide] Mundial_Lion accepted step 2 take_core` and the tracker changes, but no notice is shown; `BETA_Toast` stays stale. At spawn, 3-5 prompts are in range at once (`Shard3/Mine`, quest marker, core, board, rift), so E picks the wrong one.
- Fault fixed: `Guidance.accept` now calls `Save.toast(player, "Quest accepted: " .. step.title)`; pressing a giver during the already-active starter step now toasts `Quest already active: <title>`.
- Re-check in Play after push: E at spawn -> toast `Quest already active: BREAK THE GLOWING ROCK`; 3 swings on the rock -> offer; E at the board -> `Q_State=step`, `Q_Accepted=true`, toast `Quest accepted: TAKE THE CORE` (frame f07 shows the accepted tracker; the toast attribute was read on the server).
- Criticism: the "Tier 1 core" info card overlaps the Mica card in f07. Prompt clutter at spawn stays open.

### Round 4 - Timber, dark and vault tiers: floors, seams, walls (DONE)
- Frames: `round-04/f01-timber-floor-arrival.jpg`, `f02-timber-seam-lane.jpg`, `f03-timber-floor-seams-view.jpg`, `f04-dark-tier-floor.jpg`, `f04b-dark-tier-view.jpg`, `f05-vault-tier-floor.jpg`, `f06-vault-arena-floor.jpg`.
- Saw: timber tier floor at y -34 across x 4345..4375, z 900..960; gaps only at x 4335/4385 outside the room; walls/rails stop x 4340/4380. Walked timber with MoveTo, HP 100, floor Slate; pushing into `Seam_timber_1` reached x 4346.88 (decor, non-colliding, no fall). Dark tier (4358, -73, 1012) HP 100, walked z 1012 -> 1047, pushed through seams to x 4346.3 / 4373.1. Vault tier (4358, -115, 1108) HP 100, walked to arena z 1146 at y -114.40 (arena floor is a 0.6 step up), blocked near z 1149.6. No fall-through in any tier.
- Criticism: lighting is a white void. Timber luma 203-216 (60-63% >= 245), dark 206-210, vault 202. Floors cannot be read. Handed to lighting lane.

### Round 5 - Mine mouth and stair descent (DONE)
- Frames: `round-05/f01-mine-mouth-outside.jpg`, `f02-mine-mouth-arrival-timber.jpg`, `f03-stair-descent-to-dark.jpg`.
- Saw: mine mouth ground at (4360, 868) 0.24 Walkway plank, Landing 0.10 at 880. Walking from (4360, 3.2, 868) with MoveTo(4360, -75, 1036) descended the full CavernShaft stair: 2 s y -22 z 929, 4 s y -35.6 z 965, 6 s y -73.1 z 1001, HP 100 (88 steps, x 4360, z 882 -> 1099, y -1.8 -> -118.9).
- Criticism: f01 camera is blocked by an orange translucent beam/prop. f03 luma 187.5, still bright for a mine shaft.

### Round 6 - Surface outcrop 1 and hit point (DONE; outcrops 2 and 3 NOT checked)
- Frame: `round-06/f01-surface-outcrop-one.jpg` (luma 183.9, 28.4%).
- Saw: `VillageOutcrop_1` ground 0.60 PlazaInlay; all parts `CanCollide=false, CanQuery=false`. Cut face y 5.5 (3.4..7.6), lowest Shard2 bottom 1.69, base rock bottom 0.60 top 2.60. Stood at (4009, 3.6, 824.5), floor Slate, pushed into the seam to (4012.52, 3.60, 819.66), HP 100, no fall. Real click: `[Mining] hit point 4012.52,3.60,819.66 -> 4012.24,3.69,819.93 (0.4 out along the face normal)`, `swing 1/3 stage=CRACKED tier=village`. Hit point is visible, above ground, near the cut-face bottom.
- Criticism: surface is blown white. Outcrops 2 and 3 were not walked.

### Round 7 - Vault landing (PARTIAL)
- Frame: `round-07/f01-vault-landing.jpg`.
- Saw: teleported to (4376, -115, 1135), floor Slate, HP 100, luma 202 (48.3% >= 245), blown white. Landing -> plinths walk not done in this round.

### Round 8 - Town street and travel rifts (PARTIAL)
- Frames: `round-08/f01-town-street-walk-view.jpg` (luma 162.8, 5.0%), `f02-travel-rift-doors.jpg` (luma 173.5, 24.7%).
- Saw: StreetFloor ground 0.03 at (4060, 3.03, 790). `HG_TravelDoors`: `Door_HollowLanterns` 1 prompt at (4022, 5, 802), `Door_LostMeridian` 1 prompt at (4022, 5, 816). Both rifts show their name signs; the prompt `Travel - HOLLOW LANTERNS` is visible. Prompts were not triggered (travel moves the place).
- Criticism: town street was teleport + frames, not a full MoveTo route. Rifts are pure white glow. Mica card covers the right-centre.

### Round 9 - Bag and shop (DONE)
- Frames: `round-09/f01-bag-opened.jpg`, `f02-shop-opened.jpg`, `f03-stone-pickaxe-bought.jpg`.
- Saw: real tap on BAG (6, 993, 44, 44) opens EdgeMenu/FieldBag with header `255 Shards - 20 Glimmer`, tabs Deep Well / Gemkin / Gear / Close; Close (1230, 987, 121, 44) closes. Real tap on SHOP (202, 993, 44, 44) opens OUTFITTERS TOOLS: Miner's Chalk 10, Lantern 40, Rope 60, Stone Pickaxe `250 Shards + 20 Glimmer`, 4 BUY buttons. Real tap on the 4th BUY (1072, 827, 90, 44): `BETA_Pick` 1 -> 2, Shards 255 -> 5, Glimmer 20 -> 0; frame f03. Close (1230, 889, 153, 44) closes.
- Criticism: the price `250 Shards + 20 Glimmer` wraps to two lines (readable). The toast stays stale after the buy. GEMS / PARTY / RIDE / SET / GUIDE were not tapped in this round.

### Round 10 - Arena and Deep Well portal (PARTIAL)
- Frames: `round-10/f01-town-arena-view.jpg` (luma 42.1, 0.0%), `f02-deep-well-portal.jpg` (luma 161.1, 9.7%).
- Saw: arena at (4636, 15.03, 760), ground 12.03 Promenade. At night the arena is very dark: plain brown dirt floor and plain brown walls, no lanterns in view; it reads as an empty pit. Deep Well portal at (4247, 3.03, 810) next to the ring at (4240, ~8, 800): huge cyan-white ring, white void inside, blown background, plot signs `PLOT 2 UNCLAIMED`, `PLOT 3 UNCLAIMED`.
- Criticism: arena needs light and detail; portal interior is white.

### Round 11 - Ore node survey and hit test (PARTIAL)
- Frame: `round-11/f01-ore-node-survey.jpg` (luma 134.6, 0.1%).
- Saw: `HG_Ores` holds 36 clusters x 10 parts (`HG_Ore_Cluster_01..06`, `HG_Ore_Deep_01..12`, `HG_Ore_Gem_01..12`). Nearest surface node `HG_Ore_Shard_01` at (4875, 18, 882), ground Concrete. Stood at (4870.1, 18.0, 887.6), HP 100. Real click: `[MineLife] swing at 4872,18,887 hits 0`, `[Mining] Mundane_Lion refused: the ore node HG_Ore_Shard_01 took no hit (pick too low, too far, or spent)`.
- Criticism: the refusal message is clear, but the node is 7 studs from the stand point and the wood pick cannot hit it; no prompt or label tells the player which pick tier the node needs. Only one node was tried; deep/gem nodes were not visited.

### Round 12 - Pocket seams, dark and vault (DONE)
- Frames: `round-12/f01-dark-pocket-seams.jpg` (luma 35.1, 2.4%), `f02-vault-pocket-seams.jpg` (luma 187.8, 24.5%).
- Saw: dark pocket at (4336, -73, 1028), floor Slate, HP 100; pushed into the seam at x 4325 and reached (4325.91, -73, 1028), HP 100, no fall. Vault pocket at (4334, -115, 1140) settled at (4335.63, -115, 1140.55), floor Slate, HP 100.
- Criticism: the dark pocket is very dark (luma 35) while the vault pocket is bright (188): the tiers do not share one exposure. Seam decor does not block movement.

### Round 13 - Vault landing toward arena (DONE, fault open)
- Frame: `round-13/f01-vault-landing-to-arena.jpg` (luma 192.6, 45.0%).
- Saw: at the landing (4376, -115, 1135), floor Slate, HP 100. MoveTo(4370, -116, 1138) and MoveTo(4360, -116, 1140) both stalled: after 6.1 s each the character was still at (4376.2, -114.95, 1135.4). Raycast shows continuous floor: -118.00 `Floor` at (4376, 1135) and (4376, 1128/1120), -117.40 `Arena floor` at (4372, 1138), (4370, 1140), (4360, 1140).
- Criticism: the landing is a dead end for walking toward the arena even though the floor is continuous; something at the landing edge (a 0.6 step or a collider) stops the Humanoid. NOT fixed; needs a check in Edit. Also blown white (luma 192.6).
- Note: a later MoveTo from the surface toward the vault landing fell and was rescued to (4280.7, 3.00, 902.1) by FallSave; the fall rescue works.

### Round 14 - Surface route toward the mine (DONE)
- Frame: `round-14/f01-surface-route-toward-mine.jpg` (luma 187.2, 13.1%).
- Saw: raycast along the route: (4250, 830) `HG_DeepTrail_Deck` 0.11, (4300, 850) `HG_DeepTrail_Deck` 0.12, (4340, 865) `Spur face` 6.00; (4180, 800) hits a building `Head` 5.43 and (4210, 820) hits `Forge_RoofStepped` 24.00 (roofs, not ground). Stood at (4250, 3.11, 830), floor Slate, HP 100.
- Criticism: the trail deck is continuous, but the surface is still blown white.

### Rounds 15-20 - NOT DONE
- Round 15 (town buildings): only a server query was run: `HG_CuttingHouse` has prompt `Cutting bench / Cut core` and sign `CUTTING HOUSE`; `HG_Refinery` sign `REFINERY`; `HG_GemCutter` sign `GEM CUTTER`. No walk, no frame.
- Round 16 (HUD buttons): only GEMS was tapped; `EdgeMenu` attribute became `GEMS`. No frame, no close check. PARTY, RIDE, SET, GUIDE were not tapped.
- Rounds 17-20 (320 px HUD, remaining areas, final QC): not run. Device emulation was not reached. A desktop HUD bounds check after the RushHud fix shows `RushLine [12,358 566x42]`, `CarryLine [12,406 430x38]`, `GuideButton [12,320 150x32]`, `QuestPanel [12,214 566x96]` (no overlap at desktop size). Server FPS sample: 59.7 fps. Boot errors: 0.

## Faults found and fixed (map lane)

1. `projects/hidden-gems-beta/src/server/Guidance.luau` - `Guidance.accept` printed to the server log only, so a player who pressed the quest board saw the tracker change with no notice. Added `questToast` (uses `Save.toast`): `Quest accepted: <title>` on accept, and `Quest already active: <title>` when a giver is pressed during the already-active starter step. Pushed to Studio (`ServerScriptService.BetaServer.Guidance`), re-checked in Play (round 3, frames f06/f07).
2. `projects/hidden-gems-beta/src/client/RushHud.luau` - `layout()` put the rush line at a fixed y 302, over the FIELD GUIDE button (y 320..352) and the bottom of the quest panel. It now reads the GuideButton bounds and places the rush line 6 px under the button, or beside it on the same row when the screen is too short, and puts the carry line under it. Pushed to Studio (`StarterPlayer.StarterPlayerScripts.BetaClient.RushHud`), re-checked in Play: `RushLine [12,358 566x42]`, `CarryLine [12,406 430x38]` (round 3, f08).

Focused tests after the edits: `test_map_floor_faults.py` 20 tests OK, `test_pickaxe_carry.py` 7 tests OK. Play boot after the push: 0 errors.

## Handed to the cloud map chat (not fixed here)

- Lighting blowout: surface, town, timber, vault, landing, rifts and portal are white (luma 170-216, up to 63% >= 245). The other chat is already editing MoodLight / DayCycle / RusticLook / WorldPaint / AreaLight; those files were not touched or committed here.
- Mica Vale reveal card stays on screen and returns after dismissal; it covers the centre-right in most frames. It also overlaps the "Tier 1 core" card.
- Vault landing (4376, -115, 1135): walking toward the arena stalls at (4376.2, -114.95, 1135.4) even though the floor is continuous (Floor -118, Arena floor -117.4).
- Prompt clutter at spawn: 3-5 prompts in range at once, so E can pick the wrong one.
- Loose core despawns after 60 s; the take step was not reached in time.
- Stale toast: `BETA_Toast` keeps the old text after a shop buy.
- Arena at night is dark and plain (luma 42).
- Ore node refusal gives no tier hint.

## For Boofy (read-only HUD files; logged on BOARD-BOOFY.md)

- 320 px `WalletHud` / `GuidanceHud` overlap: still open, not verified in Play (no device emulation reached).
- Duplicate shard readouts on every frame: `HG_Hud` top-left (Shards/Glimmer), `WalletHud` rows top-right (`Shards 255`, `Glimmer 20`) and a large `255 SHARDS` pill.
- `FieldBag` shop price `250 Shards + 20 Glimmer` wraps to two lines (readable).

## For Master to decide

- Whether the lighting fix (MoodLight) lands before the next Play pass; the map cannot be judged fairly while it is white.
- Whether the Mica card should stay on screen during normal play or only show on first meet.
- Whether the vault landing needs a walk fix or is meant to be entered from the arena side only.
- Whether the 320 px HUD round is waived until Boofy fixes the read-only overlap.
- Whether the remaining rounds 15-20 must be run in a new pass.
