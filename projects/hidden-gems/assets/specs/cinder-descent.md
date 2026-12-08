# Cinder Descent — three-tier layout

Runtime: `src/shared/Deepworks.luau` owns the numbers; `src/server/CinderCore.luau` builds the
chambers. The descent is a fourth landmark expedition, not a thirteenth Atlas diamond: the
12-gem collection and the three Atlas territories are unchanged.

Origin **X 1200, Z 0**. Every tier is a separate shell connected by lift pads; there is no
single 760-stud fall. Each tier has six mining spots and two grapple anchors.

## Three views

| Tier | Front extent | Side extent | Top extent | Read |
| --- | --- | --- | --- | --- |
| Ember Shelf `Y −40` | 164 wide | 164 deep, 38 tall | 164² | warm basalt shelf, crystal bluffs |
| Glasswater Grotto `Y −300` | 148 wide | 148 deep, 38 tall | 148² | teal bioluminescence, squeeze corridors |
| Molten Abyssal Core `Y −800` | 164 wide | 164 deep, 38 tall | 164² | black basalt, magma crust, geode |

## Seven landmark points per tier

1. **Arrival platform** — `landmark + (0, +4, +22)`, the lift arrival and respawn.
2. **Floor top** — `Y = tier.y`; the 2-stud floor sits one stud below.
3. **Ceiling** — `landmark + (0, +34, 0)`; 38-stud walls.
4. **Landmark** — the tier's visual anchor: Ember crystal arch, Grotto pool, Core geode.
5. **Six vein spots** — arranged on a ring, all inside the shell radius.
6. **Two anchors** — marked `GrappleAnchor`, at `tier.y + 10` above the floor.
7. **Exit lift** — explicit `DeepLift_<from>_<to>` model with a `LiftPad`; the prompt is
   server-owned and checks the player's tier before moving them.

## Progression contract

- Gate: pickaxe **Lv 8** (`ToolCatalog.deep_requirement`). The gate prompt is on the quarry's
  south side, not a client teleport.
- Lift chain: Ember → Grotto → Core; Core → Grotto → Ember → Surface.
- Reward: deep veins use the same `make_deposit` factory and the same `award_deposit` gate.
  Their tier-aware table is Ember 34/40/21/5, Grotto 16/34/35/15 and Core 0/18/50/32 for
  Common/Rare/Epic/Legendary, so the Core is a genuine high-rarity geode. There is no deep-only
  currency and no way to claim a vein from the client.
- Atmosphere: `Deepworks.atmosphere` is applied **locally** by
  `DepthAtmosphere.luau`; two players on different tiers do not fight over `Lighting`.
- Heat: only the core tier applies **4 damage per 1.6 s tick** (2 with Petra leading the
  deck) within 25 studs of the nearest point on a `HeatHazard` strip, with a four-second
  warning cooldown.

## Hero view

The Hero view is the arrival platform looking inward: floor, three visible walls, the
landmark silhouette and the two grapple anchors. Fog and local lighting must not hide the
landmark; the floor edge stays readable at 28 studs.

## Turnaround view

| View | Ember | Grotto | Core |
| --- | --- | --- | --- |
| Front (+Z) | 164 wide, 38 tall | 148 wide, 38 tall | 164 wide, 38 tall |
| Side (+X) | 164 deep, 38 tall | 148 deep, 38 tall | 164 deep, 38 tall |
| Top (+Y) | 164², six veins on a ring | 148², six veins | 164², six veins |

## Exploded structural view

Each tier separates into **shell** (floor, ceiling, four walls), **ribs** (ten broken
rock pieces), **crystal gallery** (six tier crystals), **landmark** (the tier-specific
assembly), two grapple anchors, and the lift furniture. Nothing decorative collides.

## Seven-point numerical build

1. **Overview** — three shells at Y **−40**, **−300**, **−800**; 164/148/164 studs wide
   and 38 studs tall, with landmark and spawn offsets from `Deepworks`.
2. **Proportions** — floor/ceiling **38%**, walls **27%**, ribs **13%**, crystals **12%**,
   landmark **10%** of the shell silhouette.
3. **Parts** — each tier's shell core is exactly **22 BaseParts** (6 shell pieces, 10
   ribs, 6 tier crystals) plus **2 grapple anchors** and one landmark assembly. Lift
   furniture is four lifts plus one surface return; the Warden is its own 9-part sheet.
4. **Palette** — Ember `#5C3426`/`#FF9A52`; Grotto `#103E44`/`#5CEEE0`; Core
   `#16121A`/`#FF582E`; anchors use their tier accent Neon.
5. **Emissive** — tier crystals and anchors have accent PointLights; heat zones are Neon
   strips, never a global Lighting change.
6. **Articulation** — none of the shell moves. Lifts are server-owned pad prompts; the
   Warden's `Dormant` attribute is the only state change.
7. **Conflict rule** — the Hero arrival view fixes the spawn, floor and landmark
   sightline; a turnaround measurement that disagrees is overridden.

## Build budget

- Primitive shells, ribs, crystals, geode shards, lifts and the Warden: no new uploaded
  assets.
- One server-side `Highlight` for a scanner pulse, one temporary charge part and one flare
  part at a time per activation.
- The map is independent: a failed `CinderCore.build` must leave the quarry, Wilds and other
  expeditions playable.
