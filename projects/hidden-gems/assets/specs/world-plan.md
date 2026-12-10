# Hidden Gems — whole-world plan (v60)

Status: **authored before geometry.** Runtime owner: `src/shared/WorldPlan.luau`.
The plan is pure data. It owns no part, reward or prompt. It gives the server builders,
the world inspector and the headless test one answer to: *which layer owns this place, and
what may not touch it?*

## Hero view

The Hero view is the **Glasswater Harbor at dawn**, looking from the south pier across
the seven island silhouettes. The quarry hub is behind the camera; the Tideferry float and
the three harbor outposts are in the near frame; the **volcano** is a black cone on the
south-east horizon; **Skyreach** is a separate gold-green island in the high sky; the
deep-ocean water column and the Cinder entrance are below the harbor stone. If an island,
dock or HUD depth marker disagrees with this one framing, the Hero view wins.

## Turnaround view

A full turn from the same point must show four readable layers:

| Turn | What must read |
| --- | --- |
| North / down | Quarry stone, Cinder lift and the three Atlas expedition gates. |
| East / south-east | Seven island shores, the harbor lighthouse, the volcano cone and its smoke. |
| South / west | The 140-stud pier, ferry float, reef dome line, open ocean to the horizon. |
| Above | Skyreach's keel, waterfall, sky dock and the high-air lane at Y 402. |

Every place belongs to exactly one layer below. Docks and outposts are surface water
destinations, apart from the one sky landing. The deep-ocean bands are vertical owners,
not seven more islands. The Cinder chambers are an enclosed map under the surface, not
open ocean.

## Exploded structural view

| Layer | Y volume | Contents |
| --- | --- | --- |
| Surface Archipelago | −2 to 260 | Quarry hub, seven islands, volcano, two Atlas annexes, surface structures, 10 outposts, 9 docks |
| Skyreach | 300 to 480 | Skyreach island, sky dock, sky outpost, the Sky Manta lane and Crown Isle with its bridge |
| Glasswater Deep | −1,080 to −2 | Six ordered marine bands, ocean structures, 12 marine seams |
| Cinder Descent | −880 to −20 | Ember Shelf, Glasswater Grotto, Molten Abyssal Core and the Warden arena |

## Seven-point numerical contract

1. **Overview** — 49 owned places in exactly four layers. Surface islands are radius **430**
   on a **1,440** ring around a **300**-stud quarry hub. Skyreach is radius **430** at
   **Y 330**; Crown Isle is radius **340** at **(−1150, 330, 0)**, joined to Skyreach by an
   18-stud bridge. The ocean is **3,980 × 3,980**, waterline **Y −1.5**, floor **Y −1,080**.
2. **Proportions** — surface owns 11 anchor places (hub, 7 islands, volcano, 2 annexes),
   sky owns 2 anchor islands, ocean owns 6 bands, Cinder owns 3 tiers; 8 structures,
   10 outposts and 9 docks complete the ownership map.
3. **Complete parts** — every source entity is owned exactly once: 7 islands, 6 marine
   zones, 3 Cinder tiers, 8 Abyss structures, 10 archipelago outposts, 9 docks, 3 Atlas
   territories, 7 vehicles, 28 discoveries, 18 echo sites, 6 wildlife species, 3 mythicals,
   3 wayfarers and 8 abyssal NPCs.
4. **Palette and material** — each layer keeps one horizon colour: surface `#7CBF84`,
   sky `#F6CD6C`, ocean `#54A2B8`, Cinder `#FF6648`. The palette is a coherence key,
   not a rule that forces every prop to one material.
5. **Glow and particles** — layer landmark lights stay inside the authored ranges:
   surface 12–46 studs, sky 42–70, ocean 16–70, Cinder 16–50. No client creates a
   reward-bearing light or part.
6. **Articulation** — terrain is static. Moving content is limited to vehicles
   (server-driven), wildlife/mythicals (server orbit), NPC root wander and the Cinder
   lifts. No map place moves between layers at runtime.
7. **Conflict rule** — the Hero view fixes the harbor, volcano and Skyreach silhouette.
   A turnaround, exploded table or future mesh that disagrees loses. A place must not be
   moved to make another layer fit; the plan fails instead.

## Exact surface places

Hub and islands come from `ArchipelagoLayout`; the volcano from `Abyss.volcano`; annexes
from the authored server bases in `HollowLanterns.luau` and `LostMeridian.luau`.

| Place id | Kind | X | Y | Z | Radius |
| --- | --- | ---: | ---: | ---: | ---: |
| `quarry` | hub | 0 | 0 | 0 | 300 |
| `island-meadow` | island | 1440.0 | 0 | 0.0 | 430 |
| `island-pines` | island | 897.8 | 0 | 1125.8 | 430 |
| `island-lake` | island | −320.4 | 0 | 1403.9 | 430 |
| `island-canyon` | island | −1297.4 | 0 | 624.8 | 430 |
| `island-frost` | island | −1297.4 | 0 | −624.8 | 430 |
| `island-ashen` | island | −320.4 | 0 | −1403.9 | 430 |
| `island-mossback` | island | 897.8 | 0 | −1125.8 | 430 |
| `volcano` | volcano | 1650 | 0 | −1500 | 300 |
| `annex-hollow` | annex | 0 | −160 | 420 | 45 |
| `annex-meridian` | annex | −420 | 40 | 0 | 45 |
| `skyreach` | sky island | 0 | 330 | 0 | 430 |
| `crown-isle` | terraced sky island | −1150 | 330 | 0 | 340 |

Crown Isle's terraces, market shelf, rim bridge and crater mouth are owned by
`CrownPlan`; the shape and the playable path are in [`crown-isle.md`](crown-isle.md).

## Exact ocean places

Zone landmarks and bands come from `Abyss.zones`; each place uses the 230-stud half-width
of the server zone shelf.

| Place id | X | Y | Z | Radius | Band |
| --- | ---: | ---: | ---: | ---: | --- |
| `zone-reef` | 0 | −30 | 620 | 230 | −2 to −60 |
| `zone-kelp` | −760 | −110 | 0 | 230 | −60 to −180 |
| `zone-twilight` | 0 | −280 | 0 | 230 | −180 to −380 |
| `zone-ruins` | 600 | −480 | 900 | 230 | −380 to −620 |
| `zone-trench` | 0 | −760 | −900 | 230 | −620 to −920 |
| `zone-vent` | 0 | −980 | 0 | 230 | −920 to −1,080 |

## Exact Cinder places

| Place id | X | Y | Z | Radius | Envelope |
| --- | ---: | ---: | ---: | ---: | --- |
| `cinder-ember` | 1200 | −40 | −2 | 72 | −60 to −20 |
| `cinder-grotto` | 1200 | −300 | 0 | 64 | −320 to −280 |
| `cinder-core` | 1200 | −800 | −4 | 72 | −820 to −780 |

## Exact structures

All coordinates come from `Abyss.structures`.

| Place id | Layer | X | Y | Z | Radius |
| --- | --- | ---: | ---: | ---: | ---: |
| `structure-diveboard` | surface | 8 | 1 | 268 | 10 |
| `structure-subdock` | surface | −80 | −1 | 700 | 18 |
| `structure-forgedock` | surface | 1650 | 2 | −1180 | 12 |
| `structure-volcanicforge` | surface | 1650 | 5 | −1060 | 35 |
| `structure-reeddome` | ocean | 0 | −320 | 700 | 34 |
| `structure-research` | ocean | −360 | −520 | 920 | 28 |
| `structure-elevator` | ocean | 600 | −420 | 900 | 18 |
| `structure-ventcathedral` | ocean | 0 | −980 | 0 | 34 |

## Exact outposts and docks

Outposts come from `ArchipelagoLayout.outposts`; docks from `ArchipelagoLayout.docks`.
All are surface layer except the sky landing.

| Place id | X | Y | Z | Vehicles / role |
| --- | ---: | ---: | ---: | --- |
| `outpost-hub-ferry` | 22 | −1.15 | 314 | ferry, skiff, sub |
| `outpost-reef-sub` | 0 | −1.15 | 650 | sub, bathysphere |
| `outpost-sky-manta` | 0 | 330.8 | −255 | sky |
| `outpost-meadow-ferry` | 903 | −1.15 | 0 | ferry |
| `outpost-pines-ferry` | 563 | −1.15 | 706 | ferry |
| `outpost-lake-ferry` | −201 | −1.15 | 880 | ferry |
| `outpost-canyon-ferry` | −813 | −1.15 | 392 | ferry |
| `outpost-frost-ferry` | −813 | −1.15 | −392 | ferry |
| `outpost-ashen-ferry` | −201 | −1.15 | −880 | ferry |
| `outpost-mossback-ferry` | 563 | −1.15 | −706 | ferry |
| `dock-hub-dock` | 0 | 0.6 | 250 | harbor pier |
| `dock-meadow-dock` | 970 | 0.6 | 0 | island pier |
| `dock-pines-dock` | 605 | 0.6 | 758 | island pier |
| `dock-lake-dock` | −216 | 0.6 | 945 | island pier |
| `dock-canyon-dock` | −874 | 0.6 | 421 | island pier |
| `dock-frost-dock` | −874 | 0.6 | −421 | island pier |
| `dock-ashen-dock` | −216 | 0.6 | −945 | island pier |
| `dock-mossback-dock` | 605 | 0.6 | −758 | island pier |
| `dock-sky-dock` | 0 | 330.6 | −270 | sky landing |

## Ownership and coverage

`WorldPlan.coverage()` maps every non-place roster to a layer:

- **Vehicles** — land/hover → surface; water/sub → ocean; air → sky.
- **Landmarks** — discovery biome → surface/ocean/sky/Cinder.
- **Wildlife, mythicals, wayfarers** — biome → layer.
- **Abyssal NPCs** — region → ocean or surface.
- **Echo sites and all 28 discoveries** — biome → layer.

`WorldPlan.validate()` fails on:

- a missing or duplicate owner, layer or place id;
- a place outside its layer's vertical volume (annex shells exempt);
- an inverted zone or tier band;
- surface/sky overlap, an unordered waterline, or Cinder above the surface;
- a volcano/island/hub overlap;
- a surface island pair with less than **120** studs of water;
- an outpost with an unknown vehicle;
- any of the 28 discoveries, 18 echo sites, 6 wildlife species, 3 mythicals,
  3 wayfarers, 8 abyssal NPCs or 7 vehicles without a layer.

## Verification

Run from `projects/hidden-gems`:

```bash
../../.tools/luau tests/WorldPlan.spec.luau
../../.tools/luau-analyze --mode=strict src/shared/WorldPlan.luau tests/WorldPlan.spec.luau
```

The spec asserts 49 places, four layers, zero validation problems, zero unmapped content,
and the exact transition floors and landmark layers. No Studio viewport is available; this
is a geometry/source contract, not a screenshot claim.
