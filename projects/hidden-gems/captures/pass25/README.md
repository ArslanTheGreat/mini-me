# Pass 25 — the BETA hub is source and it rebuilds exactly

## 1. MapKit — proven

`projects/hidden-gems/src/server/HubMap.luau` is generated from
`projects/hidden-gems-beta/extracted/datamodel.json`: 69 rows, each with the offset from the BETA
spawn, the full rotation matrix, size, colour, material, transparency, anchored, canCollide and
shape. 12 CoreGui meshes and the empty Terrain are skipped. `HubMap.build(parent, anchor)` recreates
them, and `Boot` calls it once at the coast.

Live proof in Play:

```
count 69   attribute 69   worst sample distance 0.0000
Base   d=0.0000   Base   d=0.0000   Base   d=0.0000   Base   d=0.0000   Base   d=0.0000
Base   d=0.0000   Core   d=0.0000   Core   d=0.0000   Core   d=0.0000   Core   d=0.0000
```

Ten sampled parts sit exactly on their extracted positions; the count matches the source exactly.
The hub now lives in the repository, not only in the place file.

Two defects found on the way, both fixed: `Enum.Material.Rock` does not exist (mapped to `Granite`),
and a 9-number `CFrame.new` is invalid (`Invalid number of arguments: 9`), so the rotation now goes
through `CFrame.new(0, 0, 0, ...)`.

## 2. Hub at the coast, and the boat — half done

The hub lands at **(0, 0.5, 240)**, so the mine mouth, the harbour boat pads at z≈314 and the pier
are one short walk. `quick_summon` now skips any pad that cannot reach water.

**The launch proof did not run.** At the harbour boat pads:

```
summon=false   no skiff
```

No skiff spawned, so there is no water check and no 30+ studs/s measurement. This is the same
`false` as pass 24, now from the harbour pads rather than the garage pad, so the open question is
why `launch_point` finds no water there either. That is the first thing to probe next pass: print
the ray hit at steps 4, 20, 40 and 60 seaward from `GaragePad_skiff` at (22, −1, 314).

## 3, 4, 5 — not started

The cavern tiers, the material pass on the hub and the mining loop wiring were not built. The budget
went on generating the hub module and getting it to rebuild exactly, which it now does.

## Where this leaves the plan

Item 1 is done and proven. Item 2 has its placement done and its boat proof open. Items 3 to 5 are
untouched, and the boat still blocks nothing else.
