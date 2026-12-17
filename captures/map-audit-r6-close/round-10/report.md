# Map audit round 10 of 20 - BETA place 102583151469622

Date: 2026-12-17 UTC
Saved version: 777 (save_place ACK: location TeamCreate, status Saved, version 777, message "Saved to Roblox."; from v775; Team Create may have intermediate versions).
Published: stays version 681; nothing published.
Lock: taken 2026-12-17 01:04 UTC by PARTNER (Buffy); released 2026-12-17 01:14 UTC.

## Scope
Round 10 targets on BETA only: reduce/merge 182 waterfall beams while keeping the look; fix remaining edge/roof dark samples in SunlitQuarter, Plaza and Waterfall; check/fix safe transparent CastShadow parts; continue full audit for critical, gameplay, navigation, visual and performance faults.

## Fixed in v777
### Waterfall beams
- 182 beams -> 107: kept all 32 Braided runoff + 75 of 150 Flowing whitewater; removed 75 Flowing whitewater beams and 62 orphan attachments.
- Kept Flowing whitewater Width0/Width1 x1.5 (4 -> 6, 2.75 -> 4.125, 1.5 -> 2.25) to keep coverage.
- Final: 32 Braided runoff + 75 Flowing whitewater = 107 beams.

### Lighting balance and dark samples
- SunlitQuarter: added 12 warm fills B1.4/R60 (6 at z400/500/550 + 6 at z425/350/500); dark samples 39/132 -> 2/132, avg 0.520 -> 0.875.
- Plaza: added 11 warm fills B1.2/R40; dark samples 17/55 -> 0/55, avg 0.561 -> 0.867.
- Waterfall cave: added 5 warm fills B1.2/R40; dark samples 14/63 -> 3/63, avg 0.559 -> 0.737.
- Total fills 38 -> 66 (new 28: Sunlit 12, Plaza 11, Waterfall 5).

### Transparent CastShadow
- 51 -> 0. Fixed People.build (transparent rig parts), GirlCards.hideGirlModels (DeepWellGirls 32), CreatureShells (NeckPivot 1), TravelDoors (legacy door parts 6), ServerGuard.fixRig (Kura root 1), FireFly template (6 runtime firefly clones).
- Final Play: transparent CastShadow 0.

### Full audit
- Signs: 413 GUIs / 275 labels / 0 empty / 0 disabled.
- BETA_Nodes 53 children; 52/52 seam prompts ready.
- Prompts: 114 total / 106 enabled / 8 disabled (2 legacy travel prompts + 6 offline shard collect pads; expected).
- Highlights 83 total / 31 on; PointLight shadows 0; SpotLight shadows 2 (GateArch, ShaftLight).
- No new critical, gameplay, navigation, visual or performance fault found.

## Final Play numbers (saved v777)
- Parts: 31,780 BaseParts; CastShadow 18,520; transparent 5,838; transparent CastShadow 0.
- Lights: 1,000 total / 925 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2.
- Highlights 83 total / 31 on; BETA_Nodes 53 children; 52/52 seam prompts ready.
- Beams 107 (32 Braided runoff + 75 Flowing whitewater); fills 66 total.
- Signs 413 GUIs / 275 labels / 0 empty / 0 disabled.
- Dark samples: Sunlit 2/132 (avg 0.875), Waterfall 3/63 (avg 0.737), Plaza 0/55 (avg 0.867).
- Errors: only DataStore StudioAccessToApisNotAllowed (expected in Studio preview).

## Remaining / notes
- Sunlit 2/132 edge samples remain at (4025,-119,550) and (4050,-119,550); Waterfall 3/63 cliff/ceiling samples remain at z3140 (Terrain/CliffBack); Plaza 0.
- 8 disabled prompts are expected (2 legacy travel + 6 offline shard pads).
- No other place touched; nothing published.
