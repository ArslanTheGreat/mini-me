# Light mood proof: before and after in Studio Play

Written 2026-12-17 02:51:23 Central Standard Time Central. BETA place 102583151469622, Studio Play, no save, no publish.

Same five spots, same camera: town (plaza spawn), mine mouth, arena, seam area (timber), starter rock.
Frames are in `captures/light-mood-proof/before/` and `captures/light-mood-proof/after/` (local only, jpgs are gitignored).

## Server readback

| Reading | Before | After |
| --- | --- | --- |
| Lighting | Brightness=2.20 ExposureCompensation=0.27 ClockTime=8.49 | Brightness=1.05 ExposureCompensation=0.02 ClockTime=8.06 |
| Ambient / OutdoorAmbient | Ambient=85,78,76 OutdoorAmbient=188,165,144 | Ambient=59,55,53 OutdoorAmbient=107,96,87 |
| ColorShift / Fog | ColorShift_Top=255,226,195 ColorShift_Bottom=105,97,105 Fog=156,143,131 FogEnd=1200 | ColorShift_Top=205,170,138 ColorShift_Bottom=85,78,83 Fog=92,85,78 FogEnd=1200 |
| Atmosphere | Density=0.25 Haze=1.77 Glare=0.00 Color=223,203,182 | Density=0.31 Haze=2.46 Glare=0.00 Color=153,139,125 |
| Bloom | - | - |
| ColorCorrection | - | - |
| Parts | Parts=31254 brightParts=3112 maxLuma=0.93 neon=358 shiny=0 | Parts=31802 brightParts=0 maxLuma=0.60 neon=0 shiny=0 |
| Lights | Lights=947 hotLights=300 longLights=114 maxBrightness=3.00 maxRange=94 | Lights=996 hotLights=0 longLights=0 maxBrightness=1.60 maxRange=40 |
| MoodLight | MoodLight=nil parts=nil neon=nil lights=nil | MoodLight=true parts=731 neon=195 lights=313 |

## Frames (mean luma 0-255, share of pixels over 245 and over 250)

| Spot | Before mean | Before hot % | Before white % | After mean | After hot % | After white % |
| --- | --- | --- | --- | --- | --- | --- |
| town | 177.3 | 7.99 | 4.73 | 137.9 | 0.87 | 0.85 |
| mine_mouth | 202.1 | 31.55 | 18.91 | 152.1 | 0.06 | 0.05 |
| arena | 140.4 | 0.57 | 0.18 | 94.8 | 0.06 | 0.05 |
| seam | 61.4 | 0.06 | 0.05 | 110.9 | 0.06 | 0.05 |
| starter_rock | 180.2 | 18.3 | 7.72 | 133.8 | 0.27 | 0.26 |

## What changed

- Surface light (DayCycle): noon Brightness 2.60 -> 1.12, ExposureCompensation 0.22 -> 0.00, Ambient 85,78,76 -> 64,60,58, OutdoorAmbient 206,192,172 -> 118,108,98, ColorShift_Top 255,244,224 -> 214,184,152, fog 190,178,164 -> 104,96,88, Atmosphere density 0.20 -> 0.28, haze 1.0 -> 2.1; EnvironmentDiffuseScale 0.35 -> 0.28, EnvironmentSpecularScale 0.30 -> 0.22. The 08:06 readback above shows the interpolated morning values (B 1.05, Exp 0.02, Ambient 59,55,53, Out 107,96,87).
- Surface air (RusticLook.AIR): colour 214,206,192 -> 150,142,130, density 0.18 -> 0.26, haze 2.4 -> 2.6.
- Post grade (GemGradePost): Bloom 0.32/1.35 -> 0.16/1.75, CC Brightness -0.02 -> -0.04, Tint 255,242,228 -> 236,224,206, GemGradeAir density 0.18 -> 0.24, haze 0.45 -> 0.70, glare 0.12 -> 0.06, colour 212,190,170 -> 158,140,124.
- Map palettes (RusticLook, WorldPaint, TownDresser, ToyPalette, MineLife, Claim, CreatureSkin, RusticForms, RusticShapes, VaultDress, DeepWell, TravelDoors, SeamRush, PhysicalMining, WorldMotion, VillageCavern): plaster 214,201,176 -> 150,140,122, glass 255,224,170 -> 185,146,92, flame 255,196,120 -> 195,146,82, brass 186,146,84 -> 150,118,68, stone 196,188,170 -> 142,136,122, stoneGrey 132,130,124 -> 108,102,94, arena floor/inset 146,150,156 / 178,182,188 -> 112,116,122 / 132,136,142, arena rim Neon 150,120,220 -> Glass 110,92,160, seam cut face lerp toward white -> toward 72,74,80 (tier 1 pale now 112,115,120), water wash/foam/splash 236,250,255 -> 130,155,170.
- Lights: every source light capped at Brightness 1.6 and Range 40 (tier lamps 2.2/2.6 -> 1.1/1.5 (timber seam lamp now a soft blue 170,182,188, not near-white 206,212,214), fill 1.0/0.9/0.6 -> 0.70/0.65/0.50 and range 74-94 -> 36, vault cores 4.0 -> 1.5, travel doors 3.0/1.8 -> 1.5/1.2, area rig bench 3.0 -> 1.4, mouth 2.4 -> 1.3, seam 2.6 -> 1.4, lookout 2.0 -> 1.2, sky fill range 90 -> 36, forge 3.0/R42 -> 1.2/R36, cut blink 6/R22 -> 1.5/R18, rush beacon 1.6/R60 -> 1.2/R36, deep well 2.4 -> 1.2, beacon caps R90 -> 36).
- Neon: lantern panes, hanging lanterns, arena rim, beacon caps and the rush cap are Glass now; Neon stays on gems, shards, flames and effects.
- WorldPaint skips the vault tier (`Tier_vault`) so VaultSurfaces/VillageCavern keep their dark palette (on main without VaultSurfaces: 112,116,122 floor and 58,60,66 rock), and skips `Cut face` so the seam break face keeps the tier pale colour.
- VaultDress fill 0.8 -> 0.5, shaft 0.7 -> 0.4; live vault brightness is still driven by the other chat's uncommitted VaultFix (shaft spot 1.4, mood brightness 1.1).
- New server module `MoodLight.luau` (BETA + HL/LM map copy): runs at boot after the look pass, scales any map part above luma 0.60 down to 0.60, turns non-gem/effect Neon to Glass, caps Reflectance at 0.05 and every light at Brightness 1.6 / Range 40; skips gems, shards, effects, gem girls, gem cards and characters; never writes Lighting and never moves or deletes a part.

## Notes

- The six parts above luma 0.60 before are gone (brightParts 0, maxLuma 0.60). The 255 pixels in the town and starter rock frames are HUD text and gem/shard effects, not map parts.
- The seam frame mean went up (61 -> 111) because the old frame was dark orange under the heavy warm tint; the after frame shows the warm stone entry wall under the seam's soft blue lamp, with hot/white pixels 0.06% / 0.05% (HUD text only).
- The arena floor is violet slate now (mean 140 -> 95). The remaining violet tint is the vault preset plus the other chat's uncommitted VaultFix shaft light.
- Saved lights in the live place (PlazaFill, MineMouthFill and others) are capped at runtime by MoodLight; nothing was saved or published.
