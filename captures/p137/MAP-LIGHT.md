# p137 - the light in W02 and W03, measured

Read-only. Survey in Studio Edit mode, stills in Play. No edit, no save, no publish. Play is off.
Read on 12 Dec 2026.

## How the numbers were taken

- **One still per level**, 62 in all, camera at the centre of the level's bounds, 30 studs up and 40
  studs back, looking down at the level. The camera is free (Scriptable); no character walked
  anywhere, because p136 showed no level can be walked to.
- **Two means per still.** `mean` is the whole frame. `floor` is the lower 45% of the frame, which is
  where the level's floor sits. In W03 the sky is often in the top of the frame, so `mean` reads
  bright while the floor is black: use `floor`.
- **Reads?** is a rule, not an opinion: `floor` under 8 is **no**, 8 to 20 is **barely**, over 20 is
  **yes**. I looked at three stills myself (W02 -238.0, W02 -296.0 by its numbers, W03 -209.4) and
  they match the rule.
- **Lights** counts `PointLight`, `SurfaceLight` and `SpotLight` whose part sits inside the level's
  box, plus Neon parts and parts named lamp, lantern, crystal, glow, torch or fire. The nearest one
  is named with its position.

## 1. One line per level

### W02 Hollow Lanterns

| y | mean | floor | reads? | lights in the level (nearest) |
|---|------|-------|--------|-------------------------------|
| 161.6 | 15.0 | 10.5 | barely | 0 lights, 0 neon, 1 named |
| -16.3 | 11.5 | 8.7 | barely | 11 lights, 3 neon, 2 named; `Lamp` (20,-16.4,-399) |
| -23.5 | 7.7 | 5.4 | no | 9 lights, 0 neon, 4 named; `BridgeStone` (-70,-23.2,-317) |
| -28.4 | 9.9 | 7.6 | no | 3 lights, 0 neon, 2 named; `RootClump` (-72,-25.5,-443) |
| -38.3 | 18.8 | 16.2 | barely | **0 lights, 0 neon, 0 named** |
| -47.1 | 3.5 | 1.2 | no | 1 light, 1 neon; `GlowCaps` (-7,-47.6,-510) |
| -55.3 | 17.5 | 12.8 | barely | 3 lights, 2 neon; `RootClump` (-84,-52.9,-376) |
| -64.2 | 18.2 | 14.7 | barely | 1 light, 1 neon; `GlowCaps` (3,-58.6,-500) |
| -78.2 | 14.7 | 11.8 | barely | 5 lights, 0 neon; `Scree` (47,-77.0,-497) |
| -87.4 | 16.8 | 10.8 | barely | 2 lights, 0 neon; `FarLight` (8,-90.0,-700) |
| -103.5 | 7.7 | 6.9 | no | 23 lights, 13 neon, 25 named; `TurnLamp` (-40,-104.0,-310) |
| -108.1 | 10.7 | 9.6 | barely | 25 lights, 13 neon, 27 named; `Scree` (-23,-107.1,-33) |
| -118.6 | 31.9 | 36.8 | yes | 8 lights, 18 neon, 8 named; `WallLamp` (145,-110.0,-190) |
| -126.6 | 32.1 | 32.6 | yes | 1 light, 21 neon; `Rod` (-86,-132.8,-214) |
| -133.5 | 31.2 | 27.3 | yes | 2 lights, 12 neon; `Rod` (-86,-132.8,-214) |
| -141.3 | 24.7 | 23.6 | yes | 2 lights, 15 neon; `Rod` (70,-141.0,-146) |
| -149.4 | 25.0 | 22.7 | yes | 1 light, 10 neon; `Rod` (70,-141.0,-146) |
| -158.8 | 21.3 | 13.3 | barely | 7 lights, 8 neon, 7 named; `TerraceLamp` (-227,-166.0,-488) |
| -166.7 | 16.1 | 10.7 | barely | 11 lights, 2 neon, 10 named; `TerraceLamp` (-227,-166.0,-488) |
| -173.0 | 15.2 | 7.4 | no | 21 lights, 0 neon, 19 named; `TurnLamp` (-261,-169.0,-490) |
| -182.0 | 12.6 | 6.7 | no | 2 lights, 0 neon, 2 named; `ShroomGlow` (-358,-182.6,-440) |
| -193.0 | 11.1 | 5.3 | no | 5 lights, 0 neon, 3 named; `Spire` (-69,-193.0,-211) |
| -200.8 | 11.0 | 5.2 | no | 9 lights, 0 neon, 3 named; `ShroomGlow` (-330,-198.8,-420) |
| -207.8 | 9.9 | 4.4 | no | 9 lights, 0 neon, 3 named; `FungusStem` (-351,-208.3,-442) |
| -215.8 | 9.0 | 4.3 | no | 4 lights, 0 neon, 1 named; `FungusStem` (-330,-216.4,-428) |
| -223.6 | 8.0 | 3.4 | no | 30 lights, 3 neon, 26 named; `GalleryLantern3` (-369,-228.5,-800) |
| -231.1 | 6.8 | 1.6 | no | 70 lights, 3 neon, 78 named; `LampRock` (-76,-231.1,-190) |
| **-238.0** | 5.4 | **0.7** | **no** | 65 lights, 0 neon, 76 named; `Trigger` (-395,-237.4,-460) |
| -251.2 | 2.0 | 2.8 | no | **0 lights, 0 neon, 0 named** |
| -282.0 | 5.3 | 0.8 | no | 4 lights, 3 neon; `StillPool` (-300,-281.6,-830) |
| -296.0 | 2.0 | 0.6 | no | **0 lights, 0 neon, 0 named** |

### W03 Lost Meridian

| y | mean | floor | reads? | lights in the level (nearest) |
|---|------|-------|--------|-------------------------------|
| 91.0 | 74.1 | 63.4 | yes | **0 lights, 0 neon, 0 named** (daylight) |
| 71.8 | 66.5 | 63.3 | yes | **0 lights, 0 neon, 0 named** (daylight) |
| 61.1 | 65.8 | 65.7 | yes | **0 lights, 0 neon, 0 named** (daylight) |
| 15.0 | 12.6 | 16.0 | barely | **0 lights, 0 neon, 0 named** |
| 4.5 | 43.2 | 53.0 | yes | 33 lights, 8 neon, 60 named; `Lantern` (-11,3.8,-19) |
| -2.3 | 55.1 | 80.6 | yes | 16 lights, 2 neon, 27 named; `Lantern` (-11,-3.1,-30) |
| **-64.0** | 124.6 | 97.6 | yes | **0 lights, 0 neon, 0 named** (sky in frame) |
| -74.0 | 117.1 | 96.4 | yes | 18 SpotLights, 0 neon; `CeilingShaft` (120,-73.0,-680) |
| -87.5 | 136.8 | 129.4 | yes | **0 lights, 0 neon, 0 named** (sky in frame) |
| -93.8 | 103.9 | 99.4 | yes | **0 lights, 0 neon, 0 named** |
| -124.8 | 69.1 | 90.5 | yes | 1 light; `Cap` (0,-117.4,-321) |
| -129.9 | 79.5 | 83.2 | yes | **0 lights, 0 neon, 0 named** |
| -135.6 | 97.9 | 103.9 | yes | **0 lights, 0 neon, 0 named** |
| -143.8 | 84.1 | 96.6 | yes | 2 SpotLights; `WallWash` (220,-150.0,-560) |
| -151.3 | 33.9 | 34.2 | yes | 2 SpotLights; `WallWash` (220,-150.0,-560) |
| -158.7 | 27.6 | 17.6 | barely | 3 lights, 2 named; `Lantern` (-180,-167.4,-560) |
| -166.4 | 30.3 | 21.3 | yes | 1 light, 2 named; `Lantern` (-180,-167.4,-560) |
| -174.0 | 59.3 | 23.5 | yes | 2 lights, 4 named; `Lantern` (56,-179.1,-660) |
| -182.4 | 27.3 | 29.9 | yes | 9 lights, 18 named; `Lantern` (186,-184.6,-520) |
| -189.9 | 7.0 | **8.8** | barely | 10 lights, 20 named; `Lantern` (186,-184.6,-520) |
| -196.4 | 154.5 | 121.2 | yes | **0 lights, 0 neon, 0 named** (sky in frame) |
| -202.9 | 142.2 | 96.7 | yes | 1 light, 2 named; `Lantern` (76,-209.1,-620) |
| **-209.4** | 3.0 | **1.5** | **no** | 1 light, 2 named; `Lantern` (76,-209.1,-620) |
| -215.8 | 145.3 | 103.1 | yes | 1 light, 2 named; `Lantern` (76,-209.1,-620) |
| -222.1 | 146.7 | 105.8 | yes | 0 lights, 6 neon |
| -227.7 | 38.3 | 15.7 | barely | 14 lights, 45 neon; `GalleryLantern2` (115,-226.0,-1450) |
| -241.7 | 34.3 | 19.5 | barely | 24 lights, 10 neon, 40 named; `Cap` (0,-239.9,-1296) |
| -249.2 | 18.5 | **8.1** | barely | 25 lights, 0 neon, 53 named; `Lantern` (2,-249.9,-1310) |
| -283.7 | 138.1 | 83.8 | yes | 1 light, 2 named; `Lantern` (2,-283.9,-1390) |
| -290.2 | 135.8 | 83.8 | yes | 10 lights, 20 named; `DeepPoolWater` (45,-289.5,-1475) |
| -330.2 | 65.1 | 77.9 | yes | 1 light; `PoolWater` (520,-333.5,-690) |

W03's bright rows are mostly sky, not lamps: -64.0, -87.5, -196.4, -202.9, -215.8 and -222.1 all
have a bright top band (188 to 193) and no lights at all. Only their floors are lit, by daylight.

## 2. The three darkest levels, and what is already there

### W02 -296.0, floor 0.6

**Nothing at all.** 0 lights, 0 neon, 0 lamp parts inside the level box. 27 cells, 1,728 sq studs,
at (-24..8, -744..-704). This is the bottom of the map and it is unlit by design or by omission.
The pass must place new lamps here; there is nothing to reuse.

### W02 -238.0, the lantern floor, floor 0.7

**Plenty, but all at one end.** 65 lights, 76 lamp parts, 0 neon, over 108,928 sq studs. The nearest
is a `PointLight` on `Trigger` at (-395, -237.4, -460), which is the lantern cluster; the level runs
from x -432 to 240, so the camera at the level centre (x -96) sees black. That is one light per
1,676 sq studs, and they are bunched at the west end. The pass can reuse the lantern cluster and
must copy it east: the same lamp part, the same `PointLight` range, repeated every 40 to 60 studs.

### W02 -282.0, floor 0.8

**Almost nothing.** 4 lights and 3 Neon parts over 35,392 sq studs, nearest `StillPool` at
(-300, -281.6, -830). One light per 8,848 sq studs. Reuse the pool glow, add lamps.

### W03 -209.4, floor 1.5

**One lantern at one end.** 1 light and 2 named parts over 1,536 sq studs, the `Lantern` at
(76, -209.1, -620). The still shows a dark corridor with one bright doorway at the far end. Reuse
that lantern and the doorway; the corridor itself needs two or three more.

### W03 -249.2, floor 8.1

**25 lights over 357,696 sq studs**, one per 14,308, nearest `Lantern` at (2, -249.9, -1310). The
level is the largest floor in the map and the lights sit at its north end. Reuse the lantern family,
space copies along the route.

### W03 -189.9, floor 8.8

**10 lights and 20 lamp parts over 243,136 sq studs**, one per 24,313, nearest `Lantern` at
(186, -184.6, -520). Same story: a lit pocket, a dark remainder.

The pattern in both maps is the same: the lamp family exists (`Lamp`, `Lantern`, `TerraceLamp`,
`TurnLamp`, `GalleryLantern`, `WallLamp`, `ShroomGlow`, `GlowCaps`, `Rod`, `Cap`), it is just placed
in pockets. The pass is a copy-and-space job, not a new asset job, except at W02 -296.0.

## 3. The seam check

Each pick from p134, the nearest real ore node, and whether that node can be seen from 6 studs on
each of four sides (a ray from 6 studs away at eye height, 2 studs above the node).

### W02

| Pick | Nearest node | Distance | Node visible from 6 studs |
|------|--------------|----------|---------------------------|
| 1 (204, -219, -641) | `HG_Mushroom_02` (205, -236.6, -680) | 42 | 4 of 4 |
| 2 (150, -202, -707) | `HG_Mushroom_02` | 70 | 4 of 4 |
| 3 (114, -173, -791) | `HG_Mushroom_02` | 157 | 4 of 4 |
| 4 (18, -173, -659) | `HG_Mushroom_02` | 198 | 4 of 4 |
| 5 (-426, -173, -365) | `HG_Mushroom_03` (-395, -236.8, -460) | 119 | 3 of 4 |
| 6 (210, -108, -815) | `HG_Mushroom_02` | 187 | 4 of 4 |

### W03

| Pick | Nearest node | Distance | Node visible from 6 studs |
|------|--------------|----------|---------------------------|
| 1 (-99, -3, -236) | `HG_Geode_01` (-70, 6.8, -233) | 31 | **0 of 4** |
| 2 (81, -2, -272) | `HG_Geode_02` (76, 6.8, -190) | 83 | **0 of 4** |
| 3 (-45, -2, -266) | `HG_Geode_01` | 42 | **0 of 4** |
| 4 (21, -2, -266) | `HG_Geode_07` (-16, -27.5, -209) | 73 | **0 of 4** |
| 5 (3, -174, -1304) | `HG_Geode_04` (-100, -287.6, -1500) | 249 | **0 of 4** |
| 6 (15, -91, -314) | `HG_Geode_07` | 127 | **0 of 4** |

**The result: there is no seam at any of the twelve picks.** The picks are wall spots chosen in
p134; no ore node sits at any of them. The nearest node is 31 to 249 studs away.

- **W02's mushrooms read.** Where they are, they are visible from 6 studs on 3 or 4 sides. They are
  small (about 4x3.5x3.3 studs) and they sit in the open, so a lamp near one would make it read.
- **W03's geodes do not read at all.** All six are invisible from 6 studs on every side. They sit at
  y 6.8 and -27.5 while the ground is at -2.7, so they are inside rock or above the player's eye.
  A geode you cannot see from 6 studs is not a seam; it is a rock with a name.

## 4. The target

**W02: aim for a floor mean of 28.**
The W02 levels that already read sit at 22.7 to 36.8 (-149.4, -141.3, -133.5, -126.6, -118.6). 28 is
inside that band, so it is a brightness the map already proves it can hold, and it is 40 times the
lantern floor's 0.7 without turning the cave into a lit room. Above about 40 the rock stops reading
as rock and the cave mood goes.

**W03: aim for a floor mean of 32.**
W03 is the open-sky map: its readable floors sit at 21.3 to 105.8, and its own daylight levels are
far brighter than W02's. 32 is the low end of what already works there (-182.4 at 29.9, -174.0 at
23.5), so it keeps the deep floors dark relative to the sky while making the floor edge readable.
The gap between the two numbers is deliberate: W03 is a surface world with a cave under it, W02 is a
cave.

## Files

62 stills, one per level: `w02-L<y>.jpg` and `w03-L<y>.jpg`, with `-` written as `m` and `.` as `p`
(so W02's lantern floor is `w02-Lm238p0.jpg`).

![W02 lantern floor, floor mean 0.7](w02-Lm238p0.jpg)
![W03 -209.4 corridor, floor mean 1.5](w03-Lm209p4.jpg)
