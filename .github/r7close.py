from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

root = Path('.')
rs = root / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
data = rs.read_bytes()
sha = hashlib.sha256(data).hexdigest()
expected = 'b54cd957120f854018f7196fc2627f0c3e7886eeac53bd63850bc6b8bdbc4741'
repo_match = (len(data) == 16151 and sha == expected)
print('RusticShapes bytes', len(data), 'sha256', sha, 'expected_match', repo_match)
now = datetime.now(timezone.utc)
ts = now.strftime('%Y-%m-%d %H:%M UTC')

lock = root / 'SAVE-LOCK.md'
t = lock.read_text(encoding='utf-8')
if 'HOLDER: PARTNER (Buffy)' not in t:
    raise SystemExit('lock is not held by PARTNER (Buffy)')
t = t.replace('HOLDER: PARTNER (Buffy)', 'HOLDER: none', 1)
t = re.sub(r'SINCE: [^\n]+', 'SINCE: ' + ts, t, count=1)
t = re.sub(r'RELEASED BY: [^\n]+', 'RELEASED BY: PARTNER (Buffy)', t, count=1)
release = '''
## Release from PARTNER (Buffy), ''' + ts + '''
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
Round 7 DONE; round 8 not started. Proof at captures/map-audit-r6-close/round-07/. Round 6 acceptance close proof reconstructed from origin evidence at captures/r6-accept/final/ (no PC-chat frames). RusticShapes repo sha256 ''' + sha + ''' bytes ''' + str(len(data)) + ''' match ''' + str(repo_match) + '''.
'''
lock.write_text(t.rstrip('\n') + '\n' + release, encoding='utf-8')

board = root / 'BOARD-BOOFY.md'
bt = board.read_text(encoding='utf-8')
entry = '''### [''' + ts + '''] FROM: BUFFY

**claim holds; map audit round 7 of 20 is DONE: saved v770, cave/deep-vault walk blocker fixed, 52 seams restored after Boot cleanup, deep-floor light rig added, VaultDress ore sacks seated; new open items listed**

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as `v770` (ACK: location TeamCreate, status Saved, version `770`, message `"Saved to Roblox."`; live Studio Edit reported PlaceVersion 755 while saved content was v757; Team Create may have intermediate versions). Published stays `v681`; never published. Lock taken 2026-12-17 00:14 UTC and released as `none` after the save.
- **Critical fix:** Boot old-seam cleanup destroyed all 52 new cavern seams right after `cavern ready`; `VillageCavern.start()` now stashes them in holder.SeamStash and restores them after Boot cleanup. Clean Play boot ends `party ready`; `BETA_Nodes` 53 children (StarterRock + 52 seams), 52 ready prompts.
- **Walk proof in real Play:** town spawn `(4001.19,5.06,811.72)` -> mine mouth `(4359.97,3.10,880.16)` on Landing Slate (460 studs, 80 path waypoints, Running); mouth landing down entry stair -> Timber Floor Slate top -34.00 -> dark Floor top -76.00 -> vault Floor Slate top -118.00 at `(4359.47,-115.00,1117.63)` (320 studs moved, Running, 1 jump). Deep floor `(4202,-120.0,505)` and DARK_SPOT now have lights 5.0 studs away.
- **Other fixes:** VaultDress floorY -118 and 4 Ore sacks seated gap 0.00; deep unlit Amber glass lamps x5 lit B1.8/R30 + HG_DeepFloorLight fills B2.2/R46 and B2.0/R40; Arena floor light B0.30 -> B1.0/R34; debug markers removed; `RusticShapes.luau` repo copy checked 16151 bytes sha256 `''' + sha + '''` (match ''' + str(repo_match) + '''). Missing round 6 acceptance files written at `captures/r6-accept/final/proof.md` and `final-proof.json` (reconstructed from origin evidence, no PC-chat frames).
- **Open:** 16 deep Lamplit glass windows still unlit, 3 Lamp foot + Lampwright sign dark beyond 30 studs, hidden west-wall VaultDress stones; earlier round 6 items remain (Clutter climb, Gloaming camp, RusticFinish stalls, Sleeper, DeepField ShaftLight, 9 unanchored lights). Round 7 DONE; round 8 not started. Proof at `captures/map-audit-r6-close/round-07/`.

'''
marker = '# BOARD-BOOFY - our side only\n\n'
if marker in bt:
    bt = bt.replace(marker, marker + entry, 1)
else:
    bt = entry + bt
board.write_text(bt, encoding='utf-8')

r7 = root / 'captures/map-audit-r6-close/round-07'
r7.mkdir(parents=True, exist_ok=True)
report = '''# Map audit round 7 of 20 - cave, mine and deep vault walk blocker and audit

Date: ''' + ts + '''. BETA place 102583151469622. Lock holder PARTNER (Buffy) (taken 2026-12-17 00:14 UTC, released after save).
Saved once through `save_place` as **v770** (ACK: location TeamCreate, status Saved, version 770, message "Saved to Roblox."; live Edit PlaceVersion read 755 while saved content was v757; Team Create may have intermediate versions). Published stays **681**; nothing published.

## 1. Walk blocker root causes and fixes
- Boot flakiness: heavy no-yield scans in `BibleSweep.start()` / `ToyPalette` and the one-shot `VillageCavern.start()` hit Studio execution limits. Fixed with yields: VillageCavern 35 `task.wait()` stage yields; BibleSweep every 5000 scanned / 2000 grid cells; ToyPalette every 5000. Clean Play `BETA_BootLog`: `start > requires > save > mining > inventory > loaded > started > players ready > done > village cavern > cavern ready > old seams cleared > tools > tool ready > tool use ready > shop > shop ready > rides > rides ready > cards > cards ready > guidebook > guidebook ready > party > party ready`. Debug markers removed (VillageCavern 63643 chars, BibleSweep 12942, ToyPalette 7110).
- Critical seam wipeout: Boot clears every `BETA_Nodes` child except `StarterRock` right after `cavern ready`, destroying all 52 new seam models. Fix in `VillageCavern.start()`: snapshot old `BETA_Nodes` children at stage 01, stash new seam models in `holder.SeamStash` before returning, and `task.defer` re-parent them into `BETA_Nodes` after Boot cleanup. Play verified `BETA_Nodes` 53 children (`StarterRock` + 52 seams), holder `SeamCount=52`, 52 enabled ProximityPrompts (sample `Seam_timber_1`: Act=Mine, Obj=Timber workings seam, Enabled=true, Max=12).

## 2. Real Play walk proof (v770 content, unsaved Play before save)
- Leg A spawn -> mine mouth: start `(4001.19,5.06,811.72)`, final `(4359.97,3.10,880.16)`, ground `Landing` Slate top 0.10, PathfindingService Success / 80 waypoints, moved 460 studs, state Running.
- Leg B mouth landing -> entry stair -> timber -> dark -> vault deep floor: reset to mouth landing after Pathfinder misrouted up town roofs; then walked x=4360 z884..1120 with Humanoid:MoveTo. Snapshots: z887.2 `(4360,-0.3,887.2)` Step top -2.92 Running; z899.0 y -6.0 Step top -8.95; z915.0 y -14.2 Step top -16.99; z933.1 y -24.6 Step top -27.14; z945.1 `(4360,-31.0,945.1)` Floor Slate top -34.00 (timber); z958.6 Floor top -34.00; z979.0 y -52.0 Step top -55.00; z998.9 y -71.5 Step top -76.00; z1029.3 y -73.0 Floor Slate top -76.00 (dark); z1060.3 Step top -79.00; z1099.5 y -114.2 Step top -118.00; final `(4359.47,-115.00,1117.63)` Floor Slate top -118.00, Running, moved 320, jumps=1. The last target z1120 timed out (stuckZ=1120) though the character was already on the deep vault floor at z1117.6.
- Deep SunlitQuarter floor at `(4202,-118,505)` is solid `LedgeFloor` Slate top -120.00; it was not walked from spawn in this pass.

## 3. Audit and fixes
- Deep lights: before fixes, `(4202,-118,505)` had no enabled light within 60-106 studs and DARK_SPOT `(4095,-117,530)` floor `Worn cobbles` top -119.70 had nearest enabled light 30.9 (Guide lamp B1.25/R18; out of range). Added 5 PointLights B1.8/R30 warm `(255,200,130)` to deep unlit `Amber glass` lamps at `(4194,-91,398)`, `(4140,-111,533)`, `(4114,-111,590)`, `(4231,-111,533)`, `(4070,-111,566)`, plus folder `HG_DeepFloorLight` with `Deep floor fill` B2.2/R46 at `(4202,-113,505)` and `Dark spot fill` B2.0/R40 at `(4095,-112,530)`. Post-boot Play: nearest enabled light to both targets 5.0 studs; lights 923 total, 844 on/positive brightness; off includes 72 `HG_Ores.*.Trigger` lights by design.
- 8 Guide lamps: all 8 present and lit B1.25/R18 (`HG_SwitchbackWorks`), positions `(4108,-75,613)`, `(4047.5,-55,612)`, `(3988,-15,659.5)`, `(3987,-35,587)`, `(4047.5,-55,588)`, `(4083,-94.9,548)`, `(4107,-94.9,548)`, `(4012,-15,659.5)`.
- Fixtures: deep (y<-80) 68 fixtures; 23 own Light, 45 no own Light; 22 with no enabled light within 8-12 studs (Lamp foot 5, Lamplit glass 16, Lampwright 1); 9 beyond 30 studs (Lamp foot 3, Lamplit glass 6). 14 `Amber glass` fixtures were all unlit; 5 deep ones now lit. Holder `WindowLights=54` (lightWindows(54)). The prior "54 dark fixtures" label was not matched one-to-one; numbers above are what Play measured.
- Tier_vault Arena floor light raised B0.30 -> B1.0/R34 in VillageCavern (number change saved; not visually reviewed).
- HG_VaultDress: `VaultDress.luau` floorY -117 -> -118; `Ore sack` x4 moved from x4329.6..4334.4 to x4347.6..4352.4, z1169, y floorY+0.55. Play with vault folder excluded: 4 sacks bottom -118.00 = Floor top -118.00 gap 0.00. Rails gap -0.52..0.08; Vault cart bottom -117.45 (gap -0.05 into Arena floor); props gap -0.63..0.00; pack stone bottom rows seated, upper row gap 2.10 (stacked on lower stones). 10 west pack stones + 3 west props at x4322/4330 have no floor hit (hidden in rock outside pocket).
- Signs in mine/caves/vault/deep: 12 entries, 0 bad (deep: Stores, Coopers, Shift House, Lampwright, Stonecutters, West Bunks, Assay Office, Cable Works; VillageCavern: MINE, WELL, FOLLOW THE BEAMS).
- Ore nodes: `HG_Ores` 72 models (12 deep `HG_Ore_Deep_*`), 4096 parts; Region attr on 32 models: DeepCavern 17, ShallowCave 6, Surface 9. Seams: 52 models, 52 ready prompts.
- Travel doors: deep area door jambs x8 at y -114.93 (x3966.9, 4125.3, 4027.3, 3977.7, 4165.7, 3966.4, 4074.3, 4213.55); no travel-door model or prompt exists in the deep quarry box in this pass. Deep surface GUI count 8. No deep prompt found by the probe (prompt parent filter); treat as audit note only.

## 4. Open / round 8 candidates
- 16 deep `Lamplit glass` windows remain unlit; 3 Lamp foot + Lampwright sign were >30 studs from an enabled light before the fixes (not re-measured after fills).
- Hidden west-wall pack stones/props in HG_VaultDress (not visible/reachable); continuous spawn->vault single walk not proven because PathfindingService misrouted up town roofs; legs proved separately with a reset to the mouth landing.
- Earlier round 6 open items remain: HG_Clutter climb clusters, Gloaming camp floats/DeepFlame, market cluster, RusticFinish stalls, Sleeper at (0,-1000000,0), DeepField ShaftLight B4/R120, 9 unanchored reward/cart lights, Chest_Cyclotron Handle B0/R0.

Round 7 DONE; round 8 not started.
'''
(r7 / 'report.md').write_text(report, encoding='utf-8')

ev = {
    'round': 7, 'place_id': 102583151469622, 'date_utc': ts,
    'saved_version': 770,
    'save_ack': {'location': 'TeamCreate', 'status': 'Saved', 'version': 770, 'message': 'Saved to Roblox.'},
    'before_saved_version': 757, 'live_edit_place_version_reported': 755,
    'published_version': 681, 'published': False,
    'lock': {'holder': 'PARTNER (Buffy)', 'taken_utc': '2026-12-17 00:14 UTC', 'released_utc': ts, 'released_to': 'none'},
    'boot_log': 'start > requires > save > mining > inventory > loaded > started > players ready > done > village cavern > cavern ready > old seams cleared > tools > tools ready > tool use ready > shop > shop ready > rides > rides ready > cards > cards ready > guidebook > guidebook ready > party > party ready',
    'module_sizes': {'VillageCavern': 63643, 'BibleSweep': 12942, 'ToyPalette': 7110, 'RusticShapes': 16151, 'VaultDress': 9881},
    'rustic_shapes': {'bytes': len(data), 'sha256': sha, 'expected': expected, 'repo_match': repo_match},
    'seams': {'beta_nodes_children': 53, 'starter_rock': True, 'seam_models_with_prompt': 52, 'holder_seam_count': 52, 'prompt_ready': 52, 'sample': 'Seam_timber_1 Act=Mine Obj=Timber workings seam En=true Max=12'},
    'walk': {
        'leg_a': {'from': [4001.19, 5.06, 811.72], 'to': [4359.97, 3.10, 880.16], 'ground': 'Landing', 'material': 'Slate', 'floor_top': 0.10, 'path_status': 'Success', 'waypoints': 80, 'moved': 460, 'state': 'Running'},
        'leg_b': {'reset_to_mouth_after_pathfinder_misroute': True, 'start': [4360, 2.50, 881], 'final': [4359.47, -115.00, 1117.63], 'ground': 'Floor', 'material': 'Slate', 'floor_top': -118.00, 'moved': 320, 'jumps': 1, 'stuck_z': 1120, 'state': 'Running', 'timber_floor': -34.0, 'dark_floor': -76.0, 'vault_floor': -118.0},
        'deep_sunlit_floor': {'point': [4202, -118, 505], 'ground': 'LedgeFloor', 'material': 'Slate', 'floor_top': -120.0, 'walked': False}
    },
    'lights_deep': {'before': {'deep_floor_near_60': 'none', 'dark_spot_floor_top': -119.70, 'dark_spot_nearest': 'Guide lamp 30.9 B1.25 R18'}, 'after': {'deep_floor_nearest': 'Deep floor fill 5.0 B2.20 R46', 'dark_spot_nearest': 'Dark spot fill 5.0 B2.00 R40', 'lights_total': 923, 'lights_on': 844}, 'guide_lamps': 8, 'amber_glass_lit_deep': 5, 'deep_fixtures': 68, 'deep_no_own_light': 45, 'deep_dark_within_12': 22, 'deep_dark_beyond_30': 9},
    'vault_dress': {'ore_sacks': 4, 'sack_positions': [[4347.6, -117.45, 1169], [4349.2, -117.45, 1169], [4350.8, -117.45, 1169], [4352.4, -117.45, 1169]], 'sack_bottom': -118.0, 'floor_top': -118.0, 'sack_gap': 0.0, 'west_no_floor_pack_stones': 10, 'west_no_floor_props': 3},
    'ores': {'models': 72, 'deep_models': 12, 'parts': 4096, 'regions': {'DeepCavern': 17, 'ShallowCave': 6, 'Surface': 9}},
    'signs_mine_caves_vault_deep': {'entries': 12, 'bad': 0},
    'travel_doors_deep': {'door_jambs': 8, 'jambs_y': -114.93},
    'open': ['16 deep Lamplit glass windows unlit', '3 Lamp foot + Lampwright sign dark beyond 30 studs pre-fix', 'hidden west-wall VaultDress pack stones/props', 'earlier round 6 open items remain'],
    'debug_markers_remaining': {'VillageCavern': 0, 'BibleSweep': 0},
    'round7_done': True, 'round8_started': False
}
(r7 / 'evidence.json').write_text(json.dumps(ev, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
checks = '''Round 7 checks
- save_place ACK: location=TeamCreate status=Saved version=770 message="Saved to Roblox."
- clean Play boot: BETA_BootLog ends party ready
- seams: BETA_Nodes 53 children, 52 ready prompts, holder SeamCount 52
- walk: spawn->mouth 460 moved Running on Landing Slate 0.10; mouth->vault floor 320 moved Running on Floor Slate -118.00 (final 4359.47,-115.00,1117.63; 1 jump)
- lights: 923 total / 844 on; deep floor and DARK_SPOT nearest fill 5.0 studs
- vault sacks: 4 at gap 0.00
- RusticShapes repo sha256 ''' + sha + ''' bytes ''' + str(len(data)) + ''' expected_match ''' + str(repo_match) + '''
'''
(r7 / 'checks.log').write_text(checks, encoding='utf-8')

r6 = root / 'captures/r6-accept/final'
r6.mkdir(parents=True, exist_ok=True)
r6md = '''# Round 6 acceptance close proof (final)

Reconstructed: ''' + ts + ''', during round 7, from the round 6 proof files already committed on origin (`captures/map-audit-r6-close/round-06/report.md`, `evidence.json`, `checks.log`, `SAVE-LOCK.md`). It is not a new PC-chat run and no owner PC frames were present in the workspace; no frames are claimed.

## Result
Round 6 of 20 on BETA place 102583151469622 saved once through `save_place` as **v757** (ACK: location TeamCreate, status Saved, version 757, message "Saved to Roblox."; live Studio started on v755; Team Create may have intermediate versions). Published stays **v681**; nothing published. Lock released.

## What passed (from committed round 6 evidence)
- Gate flowers: 4 White flower parts seated, bottom 8.60 = Timber box top 8.60.
- RusticShapes boot counter fixed and synced: fresh Play attrs HG_SpotCount=39, HG_TrunkCount=359, HG_CrownCount=39, HG_BareSpotCount=0, HG_DayCycle=true, HG_LightZone=true; live RusticShapes 16151 bytes (sha256 b54cd957120f854018f7196fc2627f0c3e7886eeac53bd63850bc6b8bdbc4741).
- HG_Clutter ground seating: live edit 18821 -> 20446 chars; rebuilt 137 parts; all remaining gap>1 parts are climb-only.
- Signs: 223 GUI/sign entries, 0 text faults; held light/sign/dressing counts (862 lights place-wide at round 6 audit).
- Town walks on saved v755: 7 passed (gate_planter 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03).

## Open items recorded in round 6
- Cave/deep walks failed (no ground streaming) and VillageCavern.start() boot was flaky; fixed in round 7 (saved v770).
- HG_VaultDress Ore sack x4 gap 1.15 off floor; fixed in round 7 (saved v770).
- Clutter climb clusters, Gloaming camp floats/DeepFlame, HG_Town_Dressing market cluster, RusticFinish stalls, Sleeper at (0,-1000000,0), DeepField ShaftLight B4/R120, Arena floor light B0.30/R34 (raised in round 7), 9 unanchored reward/cart lights, Chest_Cyclotron Handle B0/R0 remain open after round 6.

## Artifacts
- `captures/map-audit-r6-close/round-06/report.md`, `evidence.json`, `checks.log` (committed on origin).
- `captures/map-audit-r6-close/round-07/` (round 7 fix and walk proof).
- Owner PC frames are not in the workspace and are not claimed in this file.
'''
(r6 / 'proof.md').write_text(r6md, encoding='utf-8')
fp = {
    'kind': 'round6_acceptance_close_final_proof', 'round': 6, 'reconstructed': True,
    'reconstructed_on': ts, 'reconstructed_in_round': 7,
    'reconstruct_note': 'Built from round 6 files committed on origin; not a new PC-chat run; no owner PC frames present in workspace.',
    'place_id': 102583151469622, 'date_utc': ts,
    'source': 'origin captures/map-audit-r6-close/round-06/{report.md,evidence.json,checks.log} and SAVE-LOCK.md; round 7 live probes for later fixes',
    'result': 'pass_with_open_items', 'saved_version': 757,
    'save_ack': {'location': 'TeamCreate', 'status': 'Saved', 'version': 757, 'message': 'Saved to Roblox.'},
    'published_version': 681, 'published': False,
    'pass_rows': ['gate flowers seated 8.60=8.60', 'RusticShapes boot counters 39/359/39/0; repo 16151 bytes sha256 b54cd957120f854018f7196fc2627f0c3e7886eeac53bd63850bc6b8bdbc4741', 'HG_Clutter seated 137 parts; remaining gap>1 climb-only', '223 sign entries 0 faults', '7 town walks passed on saved v755'],
    'fail_rows': ['cave/deep walks no ground (fixed round 7 v770)', 'VillageCavern.start boot flaky (fixed round 7 v770)'],
    'open_rows': ['Clutter climb clusters', 'Gloaming camp floats/DeepFlame', 'market cluster floats', 'RusticFinish stalls', 'Sleeper at (0,-1000000,0)', 'DeepField ShaftLight B4/R120', '9 unanchored reward/cart lights', 'Chest_Cyclotron Handle B0/R0', 'VaultDress Ore sack gap 1.15 (fixed round 7 v770)', 'Arena floor light B0.30/R34 (raised round 7 v770)'],
    'frames_present_in_workspace': False, 'frames_claimed': False,
    'notes': 'Round 6 final acceptance files were missing on origin; written in round 7 as an explicit reconstruction. Round 7 fixes are in saved v770.'
}
(r6 / 'final-proof.json').write_text(json.dumps(fp, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print('wrote round 7 proof and round 6 final proof; released lock')
