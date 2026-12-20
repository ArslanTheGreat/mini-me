# World Map - the world as the code has it

**TEST ONLY.** Docs and checker only. No game value changed. Every number on this page comes from the current code and data tables in `projects/hidden-gems`, not from older docs. Where an older note disagrees, the code wins and the page says so. Map audit pass 69.

Source files are relative to the repo root. `docs/WORLD-MAP.md` is the page; `scripts/test/world_map_check.py` checks it against the code.

## Target 1 - world values and sources

### Zones

Zone names are the `ZONE_BEDS` keys in `projects/hidden-gems/src/client/ZoneSoundscape.luau` (lines 41-50, 98-105). The sound cue names come from `layerIds` there and `projects/hidden-gems/src/shared/SoundAssets.luau`. Volume is the active bed volume after the zone logic; `wind`, `drip`, `rumble` use the depth level from `Deepworks.depth_level(y)` (y <= -750 is 3, y <= -250 is 2, y <= -20 is 1, else 0; `projects/hidden-gems/src/shared/Deepworks.luau:114-123`). `cinder` and `abyss` are cave beds; `street` and `indoor` are surface beds. When `Zone == "cinder"` and `Submerged == true`, the border point decides `cinder` inside `CINDER_RADIUS = 220` of Deepworks base `(1200, 0, 0)` and `abyss` outside (`projects/hidden-gems/src/client/ZoneSoundscape.luau:54,152-183,266-274`). `INDOOR_RADIUS = 12` around the Cutting House bench switches `street` to `indoor`; the street bed fades out in `FADE_SECONDS = 0.8` (`ZoneSoundscape.luau:51-56,185-216`).

| Zone | Sound bed | Sound cue | Volume | Source |
| --- | --- | --- | --- | --- |
| cinder | wind, drip, rumble | PickaxeSwing, PickaxeImpact, VeinBreak | wind 0.14/0.11/0.08/0.05; drip 0.02/0.055/0.09/0.125; rumble 0.02/0.06/0.10/0.14 at depth 0/1/2/3 | projects/hidden-gems/src/shared/Deepworks.luau:217-222; projects/hidden-gems/src/client/ZoneSoundscape.luau:41-50,98-105 |
| abyss | ocean, sonar | WaterLap, ReefPulse | vent/trench: ocean 0.12, sonar 0.042; ruins/twilight: ocean 0.18, sonar 0.063; other: ocean 0.24, sonar 0.084 | projects/hidden-gems/src/client/ZoneSoundscape.luau:41-50,262-274 |
| street | street | SkyWind | 0.2 | projects/hidden-gems/src/client/ZoneSoundscape.luau:50,54,171-174; projects/hidden-gems/src/shared/SoundAssets.luau:45 |
| indoor | indoor | ForestBirds | 0.06 | projects/hidden-gems/src/client/ZoneSoundscape.luau:50,55,171-174; projects/hidden-gems/src/shared/SoundAssets.luau:47 |

### Travel doors

Place ids and `CooldownSeconds = 8` come from `projects/hidden-gems/Shared/Config.luau:349-355`. Door data, arrival point, lookAt and yaw come from `Cfg.byPlace` in `projects/hidden-gems/Server/TravelDoors.luau:56-74`. `here` is the authored ground point under the door; `placeOnArrival` sets the player to the floor height plus 3 studs (`TravelDoors.luau:809-840`). Each door line uses the same cooldown from `Cfg.cooldown = cooldownSeconds(Warp.CooldownSeconds)` (`TravelDoors.luau:134`). Other travel timings in `TravelDoors.luau:130-139`: prompt distance 6; `arrivalHold = 1.5`; `attempts = 5`; `retryDelay = 1`; `floodDelay = 15`; `settleDelay = 6`.

| Place | Door to | Door here | Arrival | LookAt | Yaw | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Wellmouth (102583151469622) | Hollow Lanterns | (4022, 0.6, 802) | none (uses village spawn) | none | 90 | projects/hidden-gems/Server/TravelDoors.luau:57-65; projects/hidden-gems/Shared/Config.luau:349-353 |
| Wellmouth (102583151469622) | Lost Meridian | (4022, 0.6, 816) | none (uses village spawn) | none | 90 | projects/hidden-gems/Server/TravelDoors.luau:57-65; projects/hidden-gems/Shared/Config.luau:349-353 |
| Hollow Lanterns (107283362385679) | Wellmouth | (-7, 1.9, 4) | (0, 0.6, 0) | (0, 0.6, 4) | 0 | projects/hidden-gems/Server/TravelDoors.luau:66-77; projects/hidden-gems/Shared/Config.luau:350-354 |
| Hollow Lanterns (107283362385679) | Lost Meridian | (7, 1.9, 4) | (0, 0.6, 0) | (0, 0.6, 4) | 0 | projects/hidden-gems/Server/TravelDoors.luau:66-77; projects/hidden-gems/Shared/Config.luau:350-354 |
| Lost Meridian (86033568702773) | Wellmouth | (-7, 1.1, 4) | (0, 0.6, 0) | (0, 0.6, 4) | 0 | projects/hidden-gems/Server/TravelDoors.luau:78-89; projects/hidden-gems/Shared/Config.luau:351-355 |
| Lost Meridian (86033568702773) | Hollow Lanterns | (7, 1.1, 4) | (0, 0.6, 0) | (0, 0.6, 4) | 0 | projects/hidden-gems/Server/TravelDoors.luau:78-89; projects/hidden-gems/Shared/Config.luau:351-355 |

### Door pairs

Each pair has two door ends and the same cooldown: `CooldownSeconds = 8` seconds (`projects/hidden-gems/Shared/Config.luau:355`; `projects/hidden-gems/Server/TravelDoors.luau:134`). A blocked press inside the cooldown shows the wait line, counts down once a second and restores idle at cooldown end (`TravelDoors.luau:968-1005`).

| Pair | Ends | Cooldown | Source |
| --- | --- | --- | --- |
| Wellmouth <-> Hollow Lanterns | Wellmouth door to Hollow Lanterns at (4022, 0.6, 802); Hollow Lanterns door to Wellmouth at (-7, 1.9, 4); Hollow Lanterns arrival (0, 0.6, 0) | 8 s | projects/hidden-gems/Server/TravelDoors.luau:56-77; projects/hidden-gems/Shared/Config.luau:355 |
| Wellmouth <-> Lost Meridian | Wellmouth door to Lost Meridian at (4022, 0.6, 816); Lost Meridian door to Wellmouth at (-7, 1.1, 4); Lost Meridian arrival (0, 0.6, 0) | 8 s | projects/hidden-gems/Server/TravelDoors.luau:56-89; projects/hidden-gems/Shared/Config.luau:355 |
| Hollow Lanterns <-> Lost Meridian | Hollow Lanterns door to Lost Meridian at (7, 1.9, 4); Lost Meridian door to Hollow Lanterns at (7, 1.1, 4) | 8 s | projects/hidden-gems/Server/TravelDoors.luau:66-89; projects/hidden-gems/Shared/Config.luau:355 |

### Spawn points

These are every player start or arrival anchor in the map lane: village spawn, project fallback spawn, the two map place spawns, and the two map travel arrivals. `placeOnArrival` uses the authored arrival XZ and adds 3 studs to the floor raycast height, so the Y listed for the arrival is the authored vector before the ground raycast (`TravelDoors.luau:809-840`).

| Spawn | Coordinates | LookAt | Source |
| --- | --- | --- | --- |
| Wellmouth village spawn | (4000, 3.5, 812) | none | projects/hidden-gems/Server/ServerGuard.luau:23 (VILLAGE_SPAWN) |
| Project fallback spawn | (0, 0.5, 18) | none | projects/hidden-gems/default.project.json:40-60 (FallbackSpawn CFrame) |
| Hollow Lanterns place spawn | (0, -160, 444) | none (BASE (0, -160, 420) plus p(0, 0, 24)) | projects/hidden-gems/src/server/HollowLanterns.luau:13,410 |
| Lost Meridian place spawn | (-420, 40, 30) | none (BASE (-420, 40, 0) plus p(0, 0, 30)) | projects/hidden-gems/src/server/LostMeridian.luau:13,439 |
| Hollow Lanterns travel arrival | (0, 0.6, 0) | (0, 0.6, 4) | projects/hidden-gems/Server/TravelDoors.luau:56-59 |
| Lost Meridian travel arrival | (0, 0.6, 0) | (0, 0.6, 4) | projects/hidden-gems/Server/TravelDoors.luau:71-74 |

Older note caution: the comment in `projects/hidden-gems/Shared/Config.luau:342-348` mentions a guessed Hollow Lanterns spawn at (0, 0.5, -10) and Lost Meridian spawn at (0, 0.58, 0). That is an older note, not the builder. The code in `HollowLanterns.luau:410` and `LostMeridian.luau:439` places the spawns at (0, -160, 444) and (-420, 40, 30); the code wins here.

### WorldPlan places

`projects/hidden-gems/src/shared/WorldPlan.luau` lists **50 owned places** across the four layers (surface, sky, ocean, cinder); the values below are the exact `Plan.places()` output with the source data tables named in each row. `scripts/test/world_map_check.py` runs the real module with `.tools/luau` and checks all 50 rows. This is the full place list: hub, 7 land islands, volcano, 2 annexes, Ember Isle, 2 sky islands, 6 ocean zones, 3 Cinder tiers, 8 structures, 10 outposts and 9 docks.

| ID | Name | Kind | Layer | X | Y | Z | Radius | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quarry | Verdant Reach Quarry | hub | surface | 0.00 | 0.00 | 0.00 | 300.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-meadow | Gateway Meadow | island | surface | 1440.00 | 0.00 | 0.00 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-pines | Whispering Pines | island | surface | 897.82 | 0.00 | 1125.84 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-lake | Sunken Lake | island | surface | -320.43 | 0.00 | 1403.90 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-canyon | Redstone Canyon | island | surface | -1297.40 | 0.00 | 624.79 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-frost | Frost Ridge | island | surface | -1297.40 | 0.00 | -624.79 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-ashen | Ashen Reach | island | surface | -320.43 | 0.00 | -1403.90 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| island-mossback | Mossback Highlands | island | surface | 897.82 | 0.00 | -1125.84 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| volcano | Volcanic Forge Island | volcano | surface | 1650.00 | 0.00 | -1500.00 | 300.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| annex-hollow | Hollow Lanterns | annex | surface | 0.00 | -160.00 | 420.00 | 45.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| annex-meridian | Lost Meridian | annex | surface | -420.00 | 40.00 | 0.00 | 45.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| ember-isle | Ember Isle | island | surface | 775.00 | 0.00 | 373.00 | 210.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| skyreach | Skyreach | island | sky | 0.00 | 330.00 | 0.00 | 430.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| crown-isle | Crown Isle | island | sky | -1150.00 | 330.00 | 0.00 | 340.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-reef | Sunlit Reef | zone | ocean | 0.00 | -30.00 | 620.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-kelp | Giant Kelp Forest | zone | ocean | -760.00 | -110.00 | 0.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-twilight | Twilight Cliff | zone | ocean | 0.00 | -280.00 | 0.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-ruins | Sunken Ruins | zone | ocean | 600.00 | -480.00 | 900.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-trench | Trench Wall | zone | ocean | 0.00 | -760.00 | -900.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| zone-vent | Hydrothermal Vent | zone | ocean | 0.00 | -980.00 | 0.00 | 230.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| cinder-ember | Ember Shelf | tier | cinder | 1200.00 | -40.00 | -2.00 | 72.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| cinder-grotto | Glasswater Grotto | tier | cinder | 1200.00 | -300.00 | 0.00 | 64.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| cinder-core | Molten Abyssal Core | tier | cinder | 1200.00 | -800.00 | -4.00 | 72.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-diveboard | Harbor Dive Board | structure | surface | 8.00 | 1.00 | 268.00 | 10.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-reeddome | Reef Air-Dome | structure | ocean | 0.00 | -320.00 | 700.00 | 34.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-research | Tidewreck Research Station | structure | ocean | -360.00 | -520.00 | 920.00 | 28.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-subdock | Glasswing Sub Dock | structure | surface | -80.00 | -1.00 | 700.00 | 18.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-elevator | Ruin Elevator | structure | ocean | 600.00 | -420.00 | 900.00 | 18.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-ventcathedral | Vent Cathedral | structure | ocean | 0.00 | -980.00 | 0.00 | 34.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-forgedock | Forge Dock | structure | surface | 1650.00 | 2.00 | -1180.00 | 12.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| structure-volcanicforge | Volcanic Forge | structure | surface | 1650.00 | 5.00 | -1060.00 | 35.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-hub-ferry | Glasswater Ferry | outpost | surface | 22.00 | -1.15 | 314.00 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-reef-sub | Glasswater Reef | outpost | surface | 0.00 | -1.15 | 650.00 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-sky-manta | Skyreach High | outpost | sky | 0.00 | 330.80 | -255.00 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-meadow-ferry | Gateway Meadow Dock | outpost | surface | 903.00 | -1.15 | 0.00 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-pines-ferry | Whispering Pines Dock | outpost | surface | 563.01 | -1.15 | 705.99 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-lake-ferry | Sunken Lake Dock | outpost | surface | -200.94 | -1.15 | 880.36 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-canyon-ferry | Redstone Canyon Dock | outpost | surface | -813.57 | -1.15 | 391.80 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-frost-ferry | Frost Ridge Dock | outpost | surface | -813.57 | -1.15 | -391.80 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-ashen-ferry | Ashen Reach Dock | outpost | surface | -200.94 | -1.15 | -880.36 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| outpost-mossback-ferry | Mossback Highlands Dock | outpost | surface | 563.01 | -1.15 | -705.99 | 14.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-meadow-dock | meadow-dock | dock | surface | 970.00 | 0.60 | 0.00 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-pines-dock | pines-dock | dock | surface | 604.78 | 0.60 | 758.38 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-lake-dock | lake-dock | dock | surface | -215.84 | 0.60 | 945.68 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-canyon-dock | canyon-dock | dock | surface | -873.94 | 0.60 | 420.87 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-frost-dock | frost-dock | dock | surface | -873.94 | 0.60 | -420.87 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-ashen-dock | ashen-dock | dock | surface | -215.84 | 0.60 | -945.68 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-mossback-dock | mossback-dock | dock | surface | 604.78 | 0.60 | -758.38 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-hub-dock | hub-dock | dock | surface | 0.00 | 0.60 | 250.00 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
| dock-sky-dock | sky-dock | dock | sky | 0.00 | 330.60 | -270.00 | 20.00 | projects/hidden-gems/src/shared/WorldPlan.luau (Plan.places, built from ArchipelagoLayout, Abyss, CrownPlan, Deepworks) |
### Annex and local spots

Local named spots from the builder return tables in `HollowLanterns.luau` (BASE (0, -160, 420), lines 13 and 408-426) and `LostMeridian.luau` (BASE (-420, 40, 0), lines 13 and 437-454). Coordinates are the world result of `p(x, y, z)`. The travel doors above are the door instances at the place origin; these are the separate territory map spots.

| Spot | Coordinates | Source |
| --- | --- | --- |
| Hollow Lanterns spawn | (0, -160, 444) | projects/hidden-gems/src/server/HollowLanterns.luau:13,410 |
| Hollow Lanterns upgrade | (14, -160, 436) | projects/hidden-gems/src/server/HollowLanterns.luau:13,420 |
| Hollow Lanterns gate to quarry | (-26, -160, 442) | projects/hidden-gems/src/server/HollowLanterns.luau:13,421-423 |
| Hollow Lanterns gate to meridian | (26, -160, 442) | projects/hidden-gems/src/server/HollowLanterns.luau:13,421-423 |
| Hollow Lanterns vein 1 | (-30, -160, 428) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Hollow Lanterns vein 2 | (28, -160, 432) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Hollow Lanterns vein 3 | (-30, -160, 404) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Hollow Lanterns vein 4 | (24, -160, 396) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Hollow Lanterns vein 5 | (12, -160, 395) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Hollow Lanterns vein 6 | (-8, -160, 445) | projects/hidden-gems/src/server/HollowLanterns.luau:13,411-418 |
| Lost Meridian spawn | (-420, 40, 30) | projects/hidden-gems/src/server/LostMeridian.luau:13,439 |
| Lost Meridian upgrade | (-434, 40, 22) | projects/hidden-gems/src/server/LostMeridian.luau:13,448 |
| Lost Meridian gate to hollow | (-446, 40, 30) | projects/hidden-gems/src/server/LostMeridian.luau:13,449-452 |
| Lost Meridian gate to quarry | (-394, 40, 30) | projects/hidden-gems/src/server/LostMeridian.luau:13,449-452 |
| Lost Meridian vein 1 | (-454, 40, 20) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |
| Lost Meridian vein 2 | (-386, 40, 20) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |
| Lost Meridian vein 3 | (-450, 40, -26) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |
| Lost Meridian vein 4 | (-390, 40, -30) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |
| Lost Meridian vein 5 | (-436, 40, -38) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |
| Lost Meridian vein 6 | (-402, 40, -22) | projects/hidden-gems/src/server/LostMeridian.luau:13,440-447 |

### Cutting House and cinder border

The **Cutting House bench** sits at (4148, 8.4, 764) in Wellmouth (the `AreaLight` zone anchor uses this exact point; `CuttingHouse.build` uses base (4148, solidGroundY, 764) and the bench is 1.4 studs above that base). The **Cinder/submerged border** is the circle of radius 220 around Deepworks base (1200, 0, 0); the exact cinder-side point on the +X border is (1420, 0, 0).

| Spot | Coordinates | Source |
| --- | --- | --- |
| Cutting House bench | (4148, 8.4, 764) | projects/hidden-gems/Server/AreaLight.luau:177; projects/hidden-gems/Server/CuttingHouse.luau:234,244 |
| Deepworks base | (1200, 0, 0) | projects/hidden-gems/src/shared/Deepworks.luau:24 |
| Cinder/submerged border | (1420, 0, 0) (base + 220 on +X) | projects/hidden-gems/src/client/ZoneSoundscape.luau:54,172-183; projects/hidden-gems/src/shared/Deepworks.luau:24 |

## Target 2 - Does not cover

Kept short and honest:

- **Mine:** the mine, mine mouth, mine seams, cave light and deep mine halls are out of scope and not listed here. Mine and mine mouth stay parked and untouched.
- **Parked:** parked chibis, card art, `Shared/WalkClip.luau` and other parked or closed movement items are not covered.
- **Other content not enumerated:** this page lists places, zones, doors, spawns, arrival anchors and the named local spots above. It does **not** list every tree (`TreeSpots`), prop, NPC, seam, vehicle pad, discovery or collectible coordinate.
- **Not confirmed:** anything not confirmed is listed here. The live Studio place contents (for example the saved village spawn pad and any hand-placed instances) were not read here; only repo code and data tables were used. The exact runtime ground height under a door or arrival depends on the floor raycast at run time; the page gives the authored vector, not a measured live floor.
- **Older docs:** if an older doc or code comment disagrees with the current code or data table, the code value on this page wins.

## Target 3 - drift checker

`scripts/test/world_map_check.py` reads this page and the real code/data tables. It fails with `WORLD MAP CHECK FAILED` and a list of mismatches when a zone volume, door coordinate, cooldown, spawn, WorldPlan place, local spot or source citation drifts. Run it clean from the repo root:

```bash
python3 scripts/test/world_map_check.py
```

It ended with `WORLD MAP CHECK OK` on the clean page. A deliberately broken copy in `/tmp` (zone cinder wind volume changed from 0.14 to 0.99) ended with `WORLD MAP CHECK FAILED`; see `captures/map-audit-pass69/world-map-broken.log`.

## Target 4 - links and heading

`docs/BUCK-HANDOFF.md` and `docs/CURRENT-STATE.md` link this page. `BOARD-BUFFY.md` carries one Central-time `FROM: BUCK` heading that points at `docs/WORLD-MAP.md`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish; Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched; mine out of scope; movement closed.
