# Pickaxe look research

The held pickaxe in the v58 build read as a grey hammer: a flat slab with a vertical fin,
the blade across the body, and the hand close to the head. This note records the references
and the decisions behind the v59.3 rebuild.

## What the references agree on

- A pickaxe head is a **crescent**, not a rectangle: one long tapered pick point, one shorter
  counterweight, and a thick centre where the handle enters.
- The head sits **in the swing plane**. The pick point faces the direction of the swing, not
  across the character's chest.
- The handle is **wood**, long enough for a two-handed mining swing, with a **wrapped grip**
  and two or three bands. The hand sits near the balance point, not under the head.
- A **collar** hides the handle-to-head joint, and a small coloured core or gem gives the
  tier a readable accent at mobile size.
- Low-poly references keep the head under ~500 triangles and use flat faces, a bevel and a
  contrasting edge instead of a texture.

Sources reviewed:

- Roblox Creator Hub, *In-game tools* — the `Tool.Grip` CFrame is the tool-to-hand offset;
  the page shows incorrect and correct grip poses and says to tune the grip per tool.
  <https://create.roblox.com/docs/players/tools>
- OpenGameArt, *Low Poly Pick axe* — 58-poly pick with a curved head and a wrapped shaft.
  <https://opengameart.org/content/low-poly-pick-axe>
- CGTrader, *Stylized Pickaxe Prop* — 99-poly hand-painted pick with a crescent head and a
  leather-wrapped handle.
  <https://www.cgtrader.com/free-3d-models/industrial/tool/stylized-pickaxe-c3637539-f38a-4195-8621-e0c59dc29dc0>
- Sketchfab, *Low poly pickaxe* — 332-triangle pick with a long front point and a short back
  point.
  <https://sketchfab.com/3d-models/low-poly-pickaxe-1453ac14c3a24aab8417568e422fcf5d>
- Fab, *Low Poly Stylized Pickaxe* — hand-painted pick with a chunky centre and a tapered
  head.
  <https://www.fab.com/listings/ef4f240c-39ce-401f-9849-ecce60b38376>

## What was wrong in the old mesh

1. The blade profile was authored in the XZ plane and extruded through Y, so the pick point
   was **+X** (sideways). The character held the blade across the body.
2. A separate `BackFin` rose from z 1.42 to 2.177. It filled the 3.9-stud height but made the
   silhouette a hammer with a shark fin.
3. The head was a constant **0.44-thick** slab. The tips were 0.44 wide, so they read blunt.
4. The handle ran from -1.70 to 1.00 and the grip was at -0.35. The hand sat high on the
   shaft, close to the head.
5. Roblox can drop the GLB material colours on import. The old runtime never repainted the
   MeshParts, so the wood, brass and core arrived grey.

## What the rebuild changes

- The crescent is authored in the **YZ plane** and extruded through X. The pick point is
  **-Y in Blender**, which maps to **-Z in Roblox** (forward). The counterweight is +Z.
- The fin is gone. The crescent itself fills the silhouette: 2.08 long, 0.54 tall, 0.44
  thick at the centre.
- The blade tapers to **35% thickness** at both tips, so the points read sharp.
- The handle is **3.28 long** (bottom -2.28, collar 1.00). The grip at -0.35 is the balance
  point: 1.93 studs of shaft below the hand and 1.35 above it.
- The grip is `CFrame.new(0, -0.35, 0.05) * CFrame.Angles(-18°, 0, -4°)`, so the head sits
  ahead of the hand and the blade stays in the swing plane.
- The runtime repaints the imported MeshParts from the tier palette: wood wrap, steel body,
  light edge, brass collar and a Neon core. Name matches win; a size/position fallback
  covers importers that rename every part.
- The primitive fallback uses the same six-segment crescent, three grip bands and a front
  Neon core, so a failed asset still reads as a pickaxe.

## Evidence

- The five GLBs were rebuilt in Blender 4.5.14 LTS and re-imported cleanly: 320–504
  triangles, five materials, 0.45–0.60 × 2.08 × 3.91 studs.
- The hero, front, side and top previews were inspected. The crescent, the taper, the wood
  shaft, the bands and the tier core are visible.
- No Roblox viewport has seen the new mesh or the new grip. The open Studio place (version
  153) and the live place (version 125) still carry the old pickaxe until a new build is
  opened or published.
