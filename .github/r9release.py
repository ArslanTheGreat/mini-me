import json
import re
from pathlib import Path

ROOT = Path('.')
STAMP = '2026-12-17 01:03 UTC'

# 1. Release the lock header and add the release note.
lock_path = ROOT / 'SAVE-LOCK.md'
lock = lock_path.read_text(encoding='utf-8')
lock = re.sub(r'^HOLDER:.*$', 'HOLDER: none', lock, count=1, flags=re.M)
lock = re.sub(r'^SINCE:.*$', 'SINCE:', lock, count=1, flags=re.M)
lock = re.sub(r'^RELEASED BY:.*$', 'RELEASED BY: PARTNER (Buffy)', lock, count=1, flags=re.M)
lock = re.sub(r'^PUBLISHED:.*$', 'PUBLISHED: BETA saved v775, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v775.', lock, count=1, flags=re.M)
release_lines = [
    '',
    f'## Release from PARTNER (Buffy), {STAMP}',
    'Round 9 on BETA place 102583151469622 saved once through `save_place` as version **775** (ACK: location TeamCreate, status Saved, version 775, message "Saved to Roblox."; from v772; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.',
    'Saved edits: phone performance pass (1,766 transparent CastShadow parts off; all 61 PointLight shadows off, only 2 SpotLights keep shadows; 52 seam Highlights off; transparent shadow casters fixed in OreArt, AreaLight, PhysicalMining, ServerGuard, chest scripts, VaultFix, VaultSurfaces, DeepWell, ItemVisuals, MineLife); lighting balance (38 warm fill lights: SunlitQuarter 17, Waterfall cave 9, Plaza 8, Mine mouth 3, Deep vault entry 1; 20 CaveLamp Range 36 -> 44; StarterCabin Glass light B0.70/R24; Gloaming Bedroll x3 lowered 0.30 to gap 0.00); signs 0 empty/disabled/mojibake; no real floating props left; overbright top values checked (Heartstone B2.4/R90, PoolLight B2.4/R75, DeepLampGlow B2.6/R60 x20), no extreme >B3/R100.',
    'Final Play on saved v775: lights 972 total / 897 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2; parts 31,754 BaseParts (Part 27,985, MeshPart 230); transparent CastShadow 51 (invisible rig/legacy only); Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; fills 38; signs 413 GUIs / 275 labels / 0 empty / 0 disabled / 0 mojibake; illumination dark samples Sunlit 39/132 (avg 0.520), Waterfall 14/63 (0.559), Plaza 17/55 (0.561), Mine mouth 0/35 (0.955), Deep vault 0/37 (2.635); errors only DataStore StudioAccessToApisNotAllowed.',
    'Proof at `captures/map-audit-r6-close/round-09/`. Round 9 DONE; round 10 not started.',
]
lines = lock.splitlines()
out = []
inserted = False
for line in lines:
    out.append(line)
    if not inserted and line.startswith('PUBLISHED:'):
        out.extend(release_lines)
        inserted = True
if not inserted:
    out.extend(release_lines)
lock_path.write_text('\n'.join(out) + '\n', encoding='utf-8')

# 2. Write proof files.
proof_dir = ROOT / 'captures' / 'map-audit-r6-close' / 'round-09'
proof_dir.mkdir(parents=True, exist_ok=True)
report = '''# Map audit round 9 of 20 - BETA place 102583151469622

Date: 2026-12-17 UTC
Saved version: 775 (save_place ACK: location TeamCreate, status Saved, version 775, message "Saved to Roblox."; from v772; Team Create may have intermediate versions).
Published: stays version 681; nothing published.
Lock: taken 2026-12-17 00:49 UTC by PARTNER (Buffy); released 2026-12-17 01:03 UTC.

## Scope
Full visual quality and performance pass on saved v772: lighting balance and dark spots in town, plaza, mine mouth, caves, deep vault, SunlitQuarter; overbright lights; sign readability and text faults; floating/overlapping props; part and light counts; phone performance; remaining round 6/7 open items.

## Fixed in v775
### Phone performance
- Disabled CastShadow on 1,766 transparent parts (Transparency > 0.05) across static and runtime modules. Remaining 51 are invisible rig/legacy parts (DeepWellGirls 34, TownFolk 9, HG_TravelDoors 6, Kura_YamixX 1, VillageCavern 1).
- Disabled Shadows on all 61 PointLights; only 2 SpotLights keep shadows: D8_DescentGate.GateArch and HG_DeepCavern.ShaftLight.
- Disabled 52 seam Highlights in BETA_Nodes that used AlwaysOnTop; enabled Highlights now 31 of 83.
- Fixed transparent shadow casters in OreArt, AreaLight, PhysicalMining hit pool, ServerGuard, chest scripts, VaultFix, VaultSurfaces, DeepWell portal, ItemVisuals glow, MineLife creatures.
### Lighting balance and dark spots
- SunlitQuarter: added 17 warm fill lights B1.4/R60 (R9_SunlitFill_1..17); dark samples 109/132 -> 39/132, avg illumination 0.085 -> 0.520.
- Waterfall cave: added 9 warm fill lights (4 B1.5/R50 + 5 B1.2/R40); dark samples 51/63 -> 14/63, avg 0.107 -> 0.559.
- Plaza: added 8 warm fill lights (2 B1.4/R48 + 6 B1.2/R40); dark samples 32/55 -> 17/55, avg 0.30 -> 0.561.
- Mine mouth: added 3 warm fill lights (B1.4/R50 + 2 B1.2/R40); dark samples 8/35 -> 0/35, avg 0.79 -> 0.955.
- Deep vault entry: added 1 fill B1.0/R22; dark 0, dim 0, avg 2.635.
- Caves: 20 CaveLamp Range 36 -> 44; shadows off.
- StarterCabin Chest_Lantern Glass light B0.00 -> B0.70/R24, Shadows false; deadOn 0.
- Gloaming Bedroll x3 lowered 0.30; gap 0.00 on ReachShelf.
### Signs and props
- Signs: 413 GUIs, 275 labels, 0 empty, 0 disabled, 0 mojibake; 53 not TextScaled are nameboards/bubbleboards/boards/under-construction signs with fixed sizes; no text faults found.
- Floating props: Bedroll x3 fixed; HouseBody supported by HouseBase; Clutter crate/Queue rail/Pack stones/Sign board supported/stacked; VaultDress upper Pack stones stacked; RusticFinish roof posts on Route deck; no real floating props left.
- Overbright: 88 heuristic flags; top Heartstone B2.4/R90, PoolLight B2.4/R75, DeepLampGlow B2.6/R60 x20; no extreme >B3/R100; left as intended landmarks/camp lamps.
### Round 6/7 open items
- Bedroll x3 gap 0.30 fixed; StarterCabin Glass dead light fixed; SunlitQuarter dark spots reduced; cave lamp coverage increased; seam highlights x-ray/perf fixed; transparent shadow casters fixed; PointLight shadows reduced.

## Final Play numbers (saved v775)
- Parts: Part 27,985, MeshPart 230, Model 753; BasePart total 31,754; CastShadow 18,571; transparent 5,810; transparent CastShadow 51.
- Lights: 972 total, 897 on, 75 off (72 HG_Ores off + 3 seam extra off by Cavern.lightSeams), deadOn 0; PointLight shadows 0; SpotLight shadows 2.
- Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; seam highlights 52 off.
- Beams 182 (waterfall), ParticleEmitter 52, SurfaceGui 141, BillboardGui 272, TextLabel 318, Sound 10, ProximityPrompt 114, Decal 3, Script 8, LocalScript 19, ModuleScript 1.
- Fills 38 total (17 Sunlit + 9 Waterfall + 8 Plaza + 3 MineMouth + 1 VaultEntry).
- Errors: only DataStore StudioAccessToApisNotAllowed (expected in Studio preview).

## Remaining / notes
- 51 transparent CastShadow parts remain, all invisible rig/legacy parts; no visible transparent shadow casters.
- 182 waterfall beams remain; potential phone cost if waterfall is on screen; left for visual quality.
- 3 seam extra lights remain disabled by Cavern.lightSeams by design.
- Sunlit/Plaza/Waterfall still have some edge/roof dark samples; improved but not zero.
'''
(proof_dir / 'report.md').write_text(report, encoding='utf-8')

evidence = {
    'round': 9,
    'place_id': 102583151469622,
    'saved_version': 775,
    'published_version': 681,
    'saved_ack': {'location': 'TeamCreate', 'status': 'Saved', 'version': 775, 'message': 'Saved to Roblox.'},
    'lock': {'holder': 'PARTNER (Buffy)', 'since': '2026-12-17 00:49 UTC', 'released': '2026-12-17 01:03 UTC'},
    'final_play': {
        'parts': {'Part': 27985, 'MeshPart': 230, 'Model': 753, 'BasePart_total': 31754, 'CastShadow': 18571, 'transparent': 5810, 'transparentCastShadow': 51},
        'lights': {'total': 972, 'on': 897, 'off': 75, 'deadOn': 0, 'pointShadows': 0, 'spotShadows': 2, 'shadowLights': ['Workspace.HG_Town_G0.D8_DescentGate.GateArch|SpotLight', 'Workspace.HG_DeepCavern.ShaftLight|SpotLight']},
        'highlights': {'total': 83, 'on': 31, 'BETA_Nodes_total': 53, 'BETA_Nodes_on': 1},
        'seams': {'BETA_Nodes_children': 53, 'prompts_total': 52, 'prompts_ready': 52, 'extra_off_by_lightSeams': 3},
        'fills': {'total': 38, 'Sunlit': 17, 'Waterfall': 9, 'Plaza': 8, 'MineMouth': 3, 'VaultEntry': 1},
        'cave_lamps': {'count': 20, 'range': 44, 'shadows': False},
        'bedrolls': {'count': 3, 'gap': 0.0},
        'glass_light': {'brightness': 0.7, 'range': 24, 'shadows': False},
        'signs': {'gui': 413, 'labels': 275, 'empty': 0, 'disabled': 0, 'mojibake': 0, 'notScaled': 53},
        'illumination': {
            'Sunlit': {'samples': 132, 'dark': 39, 'dim': 9, 'avg': 0.5204},
            'Waterfall': {'samples': 63, 'dark': 14, 'dim': 10, 'avg': 0.5591},
            'Plaza': {'samples': 55, 'dark': 17, 'dim': 8, 'avg': 0.5606},
            'MineMouth': {'samples': 35, 'dark': 0, 'dim': 2, 'avg': 0.9554},
            'DeepVault': {'samples': 37, 'dark': 0, 'dim': 0, 'avg': 2.6355},
        },
        'overbright': {'heuristic_count': 88, 'top': ['Heartstone B2.4/R90', 'PoolLight B2.4/R75', 'DeepLampGlow B2.6/R60 x20']},
        'errors': ['DataStoreService: StudioAccessToApisNotAllowed: Studio access to APIs is not allowed. API: GetAsync, Data Store: HiddenGemsBeta', 'DataStoreService: StudioAccessToApisNotAllowed: Studio access to APIs is not allowed. API: GetAsync, Data Store: HiddenGemsBetaSummon1'],
    },
    'fixed': [
        'transparent CastShadow 1817 -> 51',
        'PointLight shadows 61 -> 0; SpotLight shadows 2 kept',
        'seam Highlights 52 off; enabled Highlights 80 -> 31',
        '38 warm fill lights added',
        '20 CaveLamp Range 36 -> 44',
        'StarterCabin Glass light B0.00 -> B0.70/R24',
        'Gloaming Bedroll x3 gap 0.30 -> 0.00',
        'OreArt/AreaLight/PhysicalMining/ServerGuard/chest/VaultFix/VaultSurfaces/DeepWell/ItemVisuals/MineLife transparent shadow fixes',
    ],
}
(proof_dir / 'evidence.json').write_text(json.dumps(evidence, indent=2) + '\n', encoding='utf-8')

checks = '''Round 9 checks on BETA place 102583151469622 (saved v775)
- save_place ACK: location TeamCreate, status Saved, version 775, message "Saved to Roblox."
- Play final: lights 972 total / 897 on / 75 off / deadOn 0; PointLight shadows 0; SpotLight shadows 2 (GateArch, ShaftLight)
- Parts: Part 27985, MeshPart 230, Model 753; BasePart total 31754; CastShadow 18571; transparent 5810; transparent CastShadow 51
- Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; seam highlights 52 off
- Fills 38: Sunlit 17, Waterfall 9, Plaza 8, MineMouth 3, VaultEntry 1
- CaveLamp 20 at Range 44, Shadows false; Bedroll x3 gap 0.00; StarterCabin Glass B0.70/R24 Shadows false
- Signs: 413 GUIs, 275 labels, 0 empty, 0 disabled, 0 mojibake, 53 fixed-size nameboards/bubbleboards/boards
- Illumination dark samples: Sunlit 39/132 (avg 0.520), Waterfall 14/63 (0.559), Plaza 17/55 (0.561), MineMouth 0/35 (0.955), DeepVault 0/37 (2.635)
- Overbright heuristic 88; top Heartstone B2.4/R90, PoolLight B2.4/R75, DeepLampGlow B2.6/R60 x20; no extreme >B3/R100
- Errors: only DataStore StudioAccessToApisNotAllowed (expected in Studio preview)
'''
(proof_dir / 'checks.log').write_text(checks, encoding='utf-8')

# 3. Prepend the round 9 board entry.
board_path = ROOT / 'BOARD-BOOFY.md'
board = board_path.read_text(encoding='utf-8')
if 'map audit round 9 of 20 is DONE' not in board:
    entry = f'''**claim holds; map audit round 9 of 20 is DONE: saved v775, lighting balance and phone performance pass fixed; no new critical fault found**

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as `v775` (ACK: location TeamCreate, status Saved, version `775`, message `"Saved to Roblox."`; from v772; Team Create may have intermediate versions). Published stays `v681`; nothing published. Lock released.
- **Fixed:** 1,766 transparent CastShadow parts off (51 invisible rig/legacy left); all 61 PointLight shadows off, only 2 SpotLights keep shadows; 52 seam Highlights off; 38 warm fill lights added (SunlitQuarter 17, Waterfall cave 9, Plaza 8, Mine mouth 3, Deep vault entry 1); 20 CaveLamp Range 36 -> 44; StarterCabin Glass light B0.70/R24; Gloaming Bedroll x3 gap 0.30 -> 0.00; transparent shadow fixes in OreArt, AreaLight, PhysicalMining, ServerGuard, chest scripts, VaultFix, VaultSurfaces, DeepWell, ItemVisuals, MineLife.
- **Verified:** final Play on saved v775: lights 972 total / 897 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2; parts 31,754 BaseParts (Part 27,985, MeshPart 230); transparent CastShadow 51; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; fills 38; signs 413 GUIs / 275 labels / 0 empty / 0 disabled / 0 mojibake; dark samples Sunlit 39/132 (avg 0.520), Waterfall 14/63 (0.559), Plaza 17/55 (0.561), Mine mouth 0/35 (0.955), Deep vault 0/37 (2.635); errors only DataStore StudioAccessToApisNotAllowed.
- **Open:** 51 transparent CastShadow parts remain, all invisible rig/legacy parts; 182 waterfall beams remain; 3 seam extra lights remain disabled by Cavern.lightSeams by design; Sunlit/Plaza/Waterfall still have some edge/roof dark samples.
- **Next:** round 9 DONE; round 10 not started. Proof at `captures/map-audit-r6-close/round-09/`.

### [{STAMP}] FROM: BUFFY

Round 9 of 20 on BETA place `102583151469622` only. Hollow Lanterns and Lost Meridian untouched; nothing published. Proof: `captures/map-audit-r6-close/round-09/`.

'''
    board_path.write_text(entry + board, encoding='utf-8')

print('round 9 release written')
