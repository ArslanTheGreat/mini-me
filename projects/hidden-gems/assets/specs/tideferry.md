# Original Tideferry mesh

This is the first original mesh built for Hidden Gems. It replaces the primitive water
silhouette in `src/server/VehicleBay.luau`; the server-owned chassis, seats, buoyancy,
prompts and cleanup stay unchanged. The mesh is **decorative and welded**, so a failed
asset load falls back to the existing Parts.

## Three views

| View | Extent | What must read |
| --- | --- | --- |
| Front (-Z) | X 8.4, Y 11.0 | pointed bow, mast centred over the deck, warm stern lanterns behind the cabin |
| Side (+X) | Z 15.8, Y 11.0 | low teal double-ended hull, cabin canopy, tall ivory sail |
| Top (+Y) | X 8.4, Z 15.8 | broad deck, centred mast, cargo aft, open bow and stern |

The ship is **double-ended** like a small ferry: both ends taper, with the longer point at
the bow. This makes the silhouette readable from either direction and lets the server align
the mesh by its longest axis without changing steering.

## Hero view

Three-quarter front-left, hull below the canopy and the sail catching warm morning light.
The Hero read is a **low teal hull, ivory triangular sail, white canopy, two brass lanterns at
the stern and two brown cargo crates**. It must stay distinct from the Dune Buggy and Sky Manta at 28 studs.

## Turnaround view

| View | Extent | Read |
| --- | --- | --- |
| Front (-Z) | X 8.4, Y 11.0 | bow point, mast, sail triangle |
| Side (+X) | Z 15.8, Y 11.0 | hull rocker, canopy, sail profile, cargo at stern |
| Top (+Y) | X 8.4, Z 15.8 | deck width, mast centre, bow and stern taper |

## Exploded structural view

The joined source has one root. Roblox imports it as one Model with **13 MeshParts**; the
visual groups are:

- **Hull** — custom eight-section low-poly shell, flat deck, gunwale rails, stern rudder.
- **Cabin** — four posts, raised white fabric canopy, two glass side panels, brass lanterns;
  the open helm is forward and the passenger cabin is aft.
- **Rig** — wooden mast, boom, triangular main sail, forward jib and pennant.
- **Cargo** — two crates and a rope coil on a raised outboard stern rack, above the seat tops.
- **VFX nodes** — not part of the mesh; the existing headlight, tail light and wake remain.

The source is one mesh object with thirteen material slots. Roblox imports this as **13 MeshParts**
(one per material), all welded to the chassis as one visual assembly; they are not moving pieces.

## Seven landmark points

1. **Waterline centre / pivot** — `(0, 0, 0)`. The server places the hull here; do not put
   the origin at the world centre or at the mast.
2. **Bow tip** — `(0, 0.35, -7.9)`. The bow faces Roblox LookVector (`-Z`).
3. **Stern tip** — `(0, 0.35, +6.6)`.
4. **Deck centre** — `(0, 0.9, 0)`.
5. **Mast base** — `(0, 3.9, -1.8)`, above the 3.3-stud seat top. The mast is stepped on the
   raised cabin roof, not through a seat.
6. **Masthead** — `(0, 9.4, -1.8)`.
7. **Canopy top** — `(0, 5.85, +0.7)`.

The mesh is scaled so the longest dimension is **15.8 studs**. The runtime may rotate it
90° around Y when the imported bounds are wider than they are long; that is an asset-axis
correction, not a gameplay change.

## Seven-point numerical build

1. **Overview** — `TideferryMesh`, welded vehicle visual, **8.4 × 11.0 × 15.8 studs**;
   target longest dimension **15.8**; **892 triangles**.
2. **Proportions** — hull **56%**, canopy **14%**, rig and sails **26%**, cargo/trim **4%**
   of the silhouette.
3. **Parts** — one exported mesh with thirteen material slots (Hull Teal, Hull Trim,
   Warm Wood, Deck Sand, Ivory Sail, Pale Jib, Canopy White, Brass, Sea Glass, Cargo Crate,
   Rope, Lantern Glow, Pennant Coral). Roblox imports these as **13 MeshParts**, all welded
   and non-colliding. Runtime VFX remain the
   existing `Headlight`, `TailLight` and `FerryWake`; the chassis and four seats are not part
   of this asset.
4. **Palette** — hull `#2E7080` Metal, deck `#C6A76A` Wood, canopy `#F3F7F4` Fabric, sail
   `#F4E7C8` Fabric, jib `#CFEDE6` Fabric, wood `#593C2A` Wood, brass `#F6C75B` Metal,
   cargo `#895A3A` WoodPlanks, glass `#8FD8DE` Glass.
5. **Emissive** — two brass lanterns with warm emission; no whole-ship glow. The existing
   vehicle headlight and tail light stay as separate runtime nodes.
6. **Articulation** — none. The joined mesh is welded to the chassis; the mast and sails are
   rigid. No cloth simulation, no free hinge.
7. **Conflict rule** — the Hero silhouette and seven landmarks override any Blender helper
   offset that disagrees. If the asset cannot load, the current Parts are the contract.

## Collision and rendering

- Every imported MeshPart is `CanCollide = false`, `CanQuery = false`, `CanTouch = false`,
  `Massless = true`, and welded to the chassis.
- The chassis remains the only player/traversal collision body.
- The canopy roof, mast and jib start above the **3.3-stud seat top**. The four seat volumes
  stay clear of the rig; the raised cabin gives the passenger heads room.
- There is **no separate runtime LOD**: the 892-triangle welded mesh stays present at every
  range. The primitive fallback is hidden only after the asset loads, and it remains available
  if the load fails.
- The existing primitive hull, bow, pontoons, canopy, mast, sail, jib, pennant and cargo are
  hidden only after the asset loads; they remain the fallback.

## Provenance

Original geometry authored for this project in headless Blender 4.5 LTS. No copied game
model, character, texture, logo or paid asset. The `.blend`, script, preview render and GLB
live in `projects/hidden-gems/assets/original/tideferry/`. The upload is an original Roblox
Model owned by the experience creator.
