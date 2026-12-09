# The Abyssal Forge

Status: **authored before geometry.** Runtime owners: `src/shared/Abyss.luau`,
`src/server/AbyssWorld.luau`, `src/server/Survival.luau`, `src/server/RegionNPCs.luau`,
`src/client/AbyssHUD.luau`. The data module is pure; the server builds primitives and
mounts Blender props where an original mesh exists.

## 1. Overview and footprint

- One **continuous marine world** inside the existing 3,980 × 3,980 ocean. Every coastline
  drops into open water; there is no isolated water pocket.
- One **Volcano Island** at `(1650, 0, -1500)`, radius **300**, summit **230**, caldera
  centre **180** above the sea. Access is by water vehicle, submersible or the lava-tube
  stair from the forge dock.
- Six depth zones, one vertical survival rule set, one marine codex and one forge.

## 2. Proportions and zones

| Zone | Depth band (Y) | Gem | Silhouette | Percent of ocean |
| --- | --- | --- | --- | --- |
| Sunlit Reef | −2 to −60 | Sunlit Reef Pearl | coral fans, pale limestone, turquoise light | 8% |
| Giant Kelp | −60 to −180 | Kelp Amber | vertical ribbon forests, dappled rays | 14% |
| Twilight Cliff | −180 to −380 | Twilight Aquamarine | indigo walls, loose schools, cold rim light | 20% |
| Sunken Ruins | −380 to −620 | Ruin Garnet | broken arches, columns, barnacled plinths | 18% |
| Trench | −620 to −920 | Trench Sapphire | narrow walls, drop-offs, black water | 22% |
| Vent Field | −920 to −1,080 | Abyssal Opal / Hydrothermal Core | black smokers, sulphur crust, cathedral geode | 18% |

The seabed is a set of deep rock shelves at Y −1,080. The old flat −20 floor is removed so
the water column is continuous. Coastal limestone, kelp roots, cliff pillars, ruins, vent
chimneys and the volcano base give each band a physical silhouette.

## 3. Volcano Island

- Black-sand shore ring at Y −1 to +8.
- Basalt shield rising to Y 230 with a notched caldera at Y 180.
- Caldera lava pool and two lava rivers; they are non-colliding hazard parts with server
  heat checks. They are not a free reward or a damage exploit.
- Three lava-tube entrances at the base, connected by a walkable basalt stair.
- **Volcanic Forge Outpost** at the south rim: an anvil, a lava channel, a gear terminal and
  a dock. The forge is the visual second processing step; it does not mint a second
  currency.
- Six embedded Ignis seams: Ignis Ruby, Magma Heart Diamond, Obsidian Shard; two spots per
  material on the caldera rim and lava-tube walls.

## 4. Marine and volcanic gem seams

- Ten marine seams: two in each of the five deeper zones, mounted flush on a host rock,
  reef wall or vent chimney. Surface normals face outward; no seam floats over flat sand.
- Six Ignis seams on host basalt. Each deposit carries:
  - `ZoneId`, `GemName`, `GemColor`, `PressureBand`, `HostNormal`.
- The server rolls the zone's gem table and records the find in the marine codex. The
  normal 12-card collection is unchanged.
- Mining reward remains one server-owned claim on the break. A companion contribution
  increments only the player's hit count; it cannot mint an extra break.

## 5. Structures and their read

| Structure | Position | Function |
| --- | --- | --- |
| Harbor dive board | hub pier | dive tutorial, oxygen explanation |
| Reef air-dome | `(0, -320, 700)` | oxygen refill, gear terminal, safe stop |
| Research station | `(-360, -520, 920)` | marine codex display and lore NPC |
| Sub dock | reef float | submersible summon, auto-replace |
| Ruin elevator | `(600, -420, 900)` | vertical transit between ruins and trench |
| Forge dock | volcano south shore | boat/sub arrival, forge sign |
| Volcanic Forge | `(1650, 8, -1270)` | Ignis terminal, heat warning, NPC |
| Vent cathedral | `(0, -980, 0)` | landmark geode, opal seam, no free loot |

All structures use a readable silhouette, a warm or cyan landmark light, and one
server-owned ProximityPrompt. No client-owned prompt grants currency.

## 6. Survival and gear

- Oxygen is **server meters**, not animation. Base tank 75 s; gear tiers add 55 s each.
- Pressure rating: Mk I 120 m, Mk II 300 m, Mk III 650 m, Mk IV 1,100 m. A depth beyond
  the rating applies pressure damage and a HUD warning; it does not teleport the player.
- Air-domes, the surface and the sub refill oxygen. The HUD gauge shows seconds and
  pressure in metres.
- Gear costs 450, 1,800 and 4,500 gems; each purchase is validated against the server's
  gem balance and saved with schema 5.
- Oxygen and pressure are session survival values; the gear tier is persisted. A relog
  cannot bank oxygen.

## 7. Landscape and NPC roster

Eight original archetypes, each with a distinct silhouette and three to five randomised
lines. Voice is a short client-shipped cue with pitch/cadence variation plus a subtitle
bubble; this is **not** claimed to be text-to-speech.

| NPC | Region | Read |
| --- | --- | --- |
| Marlow the Sounder | Harbor board | brass dive helmet, sonar pack |
| Ione the Kelpwarden | Kelp forest | long green coat, hooked pole |
| Tethys the Domekeeper | Reef air-dome | white/cyan pressure suit |
| Orra the Archivist | Research station | slate coat, lantern slate |
| Vale the Bell Diver | Sunken ruins | patched suit, bell helmet |
| Nix the Trench Scout | Trench wall | slim black drysuit, blue visor |
| Ignis the Forgekeeper | Volcanic Forge | basalt apron, ember mask |
| Cato the Ash Guide | Volcano dock | black sand cloak, obsidian staff |

Every one is server-built, anchored when stationed, server-patrolled when roving, and has a
ProximityPrompt plus a 16-stud ambient line trigger. The line pool is shuffled per server;
no NPC reuses the previous line twice in a row.

## 8. Conflict resolution

The ocean at Y −1.5 and the volcano caldera at Y 180 are the two horizon anchors. If a
turnaround, lava tube or HUD depth read disagrees, the **Hero view** of the continuous
ocean and the volcano silhouette wins. The playable water surface is never moved above
Y −1.5, and the volcano never moves into an existing island radius.

## 9. Verification contract

- `Abyss.validate()` checks six ordered zones, non-overlapping volcano radius, six Ignis
  seams, ten marine seams and four gear tiers.
- `Abyss.zone_at(y)` must return nil above the waterline and a zone at every sampled depth
  down to −1,080.
- HUD tests check oxygen/ pressure formatting at phone and desktop sizes.
- Server tests check that the flat seafloor is gone after `AbyssWorld.build`, the volcano
  folder exists, and every marine/ Ignis seam has a mining HP bar.
- No live viewport is available here; the layout is verified as geometry, not as a
  screenshot.
