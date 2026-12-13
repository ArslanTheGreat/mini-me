# The studio queue

The owner's rule, 12 Dec 2026: **never stop.** Work until he says stop. At the end of every job,
update these three lists, then start the first item in NEXT in the same turn. Never end a turn with
NOW empty while NEXT has something ready. Never wait for the owner, Boofy or anyone else.

Rules that do not move: never publish a place version; do not edit `src`; place work that needs a
save waits for the save lock in `SAVE-LOCK.md` and passes `scripts/save_gate.py`; one real proof per
job; no test rigs counted as proof. The owner's standing rules are one row each in
`docs/STANDING-RULES.md` - read them there, this file does not copy them.

**A job is DONE only when it is pushed.** Every DONE line carries the commit that holds it.

## DONE

| date | job | hash |
|---|---|---|
| 2026-12-12 | Map light survey of Hollow Lanterns (W02) and Lost Meridian (W03): floor, zones, seam and arrival coordinates, read in Play | `183a445` |
| 2026-12-12 | Pickaxe hold proof at p138: all five tiers imported, held, struck at 76 deg, face counts against the ladder, grip offsets named | `e682d38` |
| 2026-12-12 | W02 and W03 dressed: six graded ore nodes, the four creature kinds and eleven props per map, on ground the spawn walk reaches | `53220a1` |
| 2026-12-12 | Placement file `plans/w02-w03-placement.md`: 42 rows with ground point, yaw, size, colour and model, part recipes, the save order and the 103 word-grade nodes | `0d1cba0` |
| 2026-12-12 | Trending refresh `docs/TRENDS-2026-12-12.md`: the chart for the week of 8 Dec 2026 with dates and links, and what we copy and do not | `2a9f374` |
| 2026-12-12 | NPC look sweep: the 11 people of BETA in six family palettes at 60/30/10, 11 skin tones, one signature piece each. **11 of 11 at 60%+**, 11 head colours, joints and walk untouched, `Person_walker_one` moves 10.11 studs in 2.5 s. Stills and the dresser data are in the repo | `a0ccba0` |
| 2026-12-12 | Material library and asset cookbook: one row per material family with the Roblox material, colour range, roughness rule and where it may go, read from 39,077 parts in BETA; then the recipe for a new asset with scale, triangle budget, naming rule, file paths and the one Play check, plus the live list of naming breaks | `91dbe2b` |
| 2026-12-13 | Pass 147: the cutting house measured on the street and stopped on a 0.4-0.6 cut into the wall east of it (floor gap 0.000, seams change 0.00, 0.6 west gives 0 cuts); W03's Play walk (2,003 parts, 105.8 studs, 0 stalls, headroom 4.60, no column caught); W02's ten worst floating spots set down (15 parts, 15 of 15 at gap -0.000, v30 SAVE ACK). Numbers in `captures/p147/HOUSE-COLONNADE-W02.md` | `7363ac1` |
| 2026-12-13 | Pass 153: `src` copies refreshed (six files), six nodes back in `HG_Ore_W02`/`W03`, nodes 05 and 06 moved 20.0 and 6.0 studs clear; `SeamWalk` and `CreatureLife` in both maps with `HG_BetaServerStart`; Play closest creature to a seam 6.35 W02 and 4.17 W03; 40 to 120 band 1 seated, 4 neighbour-held, 6 refused; W02 v38/v40/v41 and W03 v42 SAVE ACK; `OreNodes` installed not started | `PENDING` |
| 2026-12-13 | Pass 152: ore wired in W02 and W03 - `BetaServer.PhysicalMining`, `Shared.Mining`, `Shared.GradeLabel` copied from `src`, six nodes into `workspace.BETA_Nodes` with `Cavern`, `StarterPack.Pickaxe`; Play mined one node per map to BROKEN and dropped a `GemCore` 2.8 studs away; eight `WaitForChild` siblings had to be placeholders or the swing waits for ever; W02 v37 and W03 v40 SAVE ACK; W02 look band 3-40 empty, 5 refused, two nodes clip other geometry | `f10e7fb` |
| 2026-12-13 | Pass 151: W02 v35 SAVE ACK - 6 more parts seated (3.24 to 8.40 studs), 5 refused with a part in the landing, 227 -> 224; W02 Play at v35: 5 of 5 lamps in sight from the floor (PointLight 1.5/30), 0 of 5 gills in sight because they sit 0.6-1.6 above the ground; W03's band holds 0 props (10 effect parts: 5 `WallWash`, 3 `ShaftSource`, 1 `DustVolume`), the run that moved them was undone in full, W03 not saved. The 13 slope rods are closed as rock by the owner's word | `8a7000b` |
| 2026-12-13 | Pass 150: W02 walked in Play (gill walk 36.2 studs 0 stalls; deep hall 83.1 studs, 0 stops, headroom 20.67; 5 lamps at PointLight 1.5/30 and 0.01 from their wall, all 5 in sight) and W03 walked (stops at z -243.5 with the wall 0.44 in front, 0 of 75 cross-rays through); 19 floaters and the architrave correction recorded as deliberate in `docs/PLACE-CONTRACT.md`; W02 v33 SAVE ACK with 17 more parts seated, 2 refused, 231 -> 227 | `d0ca904` |
| 2026-12-13 | Pass 149: W03 v39 (all 13 wall parts re-read, the two far slabs at the run's measured 10 not 18) and W02 v32 (one gill thickness 2.50 closing 5 of 5 seams, 5 `CoolWallLamp`s onto their walls at 0.01, 3 turned 90 deg) - both SAVE ACK; the architraves measure clear so 0 parts lowered, and 0 parts have no floor within 600. Numbers in `captures/p149/W03-WALL-W02-GILLS-LAMPS.md` | `dae1ff2` |
| 2026-12-13 | Pass 148: the cutting house moved 0.6 west and closed (plinth 4144.80..4150.00, gap 0.000, 0 cuts, seams unchanged, BETA v381 SAVE ACK, Play walk 163.4 studs and +1.61 onto the bench); W03's plaza stair climbs 31.0 studs both ways so nothing was built, the vault shaft stays sealed, and the `WallN` bands damaged by my own cut are rebuilt (W03 NOT saved, v35 stands); W02's next 9 spots set down (240 -> 231 floating, 3 refused), W02 v31 SAVE ACK. Numbers in `captures/p148/HOUSE-COLONNADE-W03-W02.md` | `788d6e2` |
| 2026-12-13 | Pass 146: the last 3 flicker pairs closed (12.055/12.050 against 12.070, test 3 → 0); the W03 colonnade measured whole (10 of 10 on `Column_A_W`/`B`/`E_1`, 0 parts added, clearance 41.91); W02's first Play walk (1,841 parts, 166 studs, one stop at z −97.8). BETA v378, SAVE ACK. Numbers in `captures/p146/FLICKER-CUTTING-COLONNADE-W02.md` | `bcf758d` |
| 2026-12-12 | Portal rifts: both arches in Wellmouth now wear the destination's colour (green-teal to Hollow Lanterns, blue-violet to Lost Meridian, gold back to Wellmouth), the lintel gem takes the same colour, and the 12-stud step reads the nearest player. Proven in Play: 18 deg/s turn, rim 1.20 to 3.00, floor 0.60 to 1.80, 8.00 x 5.60 opening. Stills and the report are in `captures/p141/RIFT.md` | `a0291e6` |

## NOW

**Pass 153: the two clipping nodes are moved, the creatures walk in both maps, and the 40 to 120 band is
closed.** Numbers: `captures/p153/W02-W03-NODES-CREATURES-BAND.md`.

**Versions:** W02 **v38** (nodes), W02 **v40** (creatures), W02 **v41** (look band), W03 **v42**
(creatures). All SAVE ACK, nothing published.

**The copies from `src` were stale.** The current `PhysicalMining` reads `HG_Ore_<map>` folders and a
string grade; `GradeLabel` has `number` and `letter`. Six files were recopied byte for byte, and the six
nodes went back into `workspace.HG_Ore_W02` / `HG_Ore_W03`, which is what the contract names.

**The two nodes:** `HG_Ore_W02_05` 20.0 studs to (17.8, -24.3, -436.1), `HG_Ore_W02_06` 6.0 studs to
(9.4, -59.6, -494.1); both boxes clear, both still grade IV and V with `Hits 3` and `SeamTier stone`.
A first attempt dropped 05 twenty-nine studs down a shaft and was undone in full.

**Play:** every node in both maps can be reached from a 4-stud stand (4.6 to 5.3 studs, inside the
13-stud reach), each still 0.47 to 0.50 below the floor line. Closest creature to a seam: **6.35** W02,
**4.17** W03, never under 4.00.

**The band:** 11 parts in 40 to 120 touched nothing; **1 seated** (`Stem`, 58.4 studs onto `Terrain`),
**4 held by a neighbour** (one borderline), **6 refused** with parts in the landing box.

**`OreNodes` is installed and not started**, because its boot rewrites `SeamTier` to `seam` and the owner
keeps `stone`.

Next, in this order:

1. **The owner's word on `SeamTier`**: keep `stone` and leave `OreNodes` unstarted, or start it and take
   `seam`.
2. **The six refused 40 to 120 parts**: each needs the parts in its landing box moved first.
3. **W03's 40 to 120 band**, the same measure.
4. **W03's creature margin**: 4.17 is 0.17 over the line.
5. **The mine** and the cards stay parked.

Card work and the bag belong to the build side this pass: do not touch them.

Then the 232 model names in NEXT 1.

## Carried forward from the NPC look sweep

The look is proven in Play but **not in the place**: the 11 people are built at runtime, so the
colours vanish on stop and nothing was saved (no save, by the rules). `plans/npc-look-p140.luau`
holds the palettes, skins and signature pieces in the shape of the `TownDresser.luau` `DRESS` table.
Whoever owns `src` folds it in; it is NEXT item 2.

## NEXT

1. **Save both maps with a before-and-after diff.** Blocked on the lock. When it frees, save W02 then
   W03, one map per lock. Rows and save checks are in `plans/w02-w03-placement.md`.
2. **Fold the p140 NPC look into `src/server/TownDresser.luau`**, so it survives a restart. Data and
numbers are ready in `plans/npc-look-p140.luau` and `captures/p140/NPC-LOOK.md`. Needs the chat that
owns `src`.
3. **Creature behaviour on W02 and W03**: walk, call, flee, and the lantern-fungus "shut the cap"
signal. The models are placed; nothing drives them yet. Needs a place save and a code owner.
4. **The 655 parts loose at the `Workspace` root in BETA**, after the 232 names. It needs a save.
   List is in `docs/ASSET-COOKBOOK.md` section 6.
5. **Replay one placement row from the file alone.** Rebuild `HG_Ore_W02_01` from
   `plans/w02-w03-placement.md` section 2, part by part, in a temp folder, and compare it with the
   placed one. A file that cannot be replayed is not a record.

## PARKED - chibis, then the mine (owner's word)

**Parked by the owner, 12 Dec 2026, and nothing here is claimed by either side.** The chibis are
parked just before the mine, and all card art waits until the owner sends the new images. The mine
is parked for very last: no riser, no floating parts, no rock skirt, no seams, no cave light, no
deep halls. `mine-parked` and `chibis-parked` in `docs/STANDING-RULES.md`.

- **The 43 chibis with a feminine face**, and all card art. Only 22 of 43 have a painted card; the
owner is sending new images, so nothing is decided or built until they arrive. Audit is in
`captures/p140/CHIBI-START.md`.
- **Grade letters on the 103 word-grade nodes.** Written and ready: `plans/w02-w03-grades.md` (39
W02 nodes, 64 W03 nodes, the letter each one gets) and `plans/w02-w03-grades.luau`, one map per
run. It covers deep halls and `ServerStorage` nodes, so it waits with the mine. Nothing has run.
- The mine placement rows in `plans/w02-w03-placement.md` section 4 and the save checks that name
mine parts. The six above-ground nodes per map are claimed by PARTNER in `plans/BOOFY-CLAIM.md`; they
are not parked.
- Creature homes inside the mine, and cave light on W02 and W03.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. If a NOW job is blocked (for example on the save lock), it goes back to
  NEXT with the block written beside it and the next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up.
