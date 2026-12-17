# Map audit round 9 of 20 - BETA place 102583151469622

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
