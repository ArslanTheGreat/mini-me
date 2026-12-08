# Utility tools

Runtime: `src/server/ToolFactory.luau` builds readable primitives, then `Boot.luau` owns the
behavior. All six are alternate approaches to the same server-owned seam; none grants a
separate reward path.

Common rules: one **0.34 × 2.20 × 0.34** handle at tool origin, all decoration `Massless`,
`CanCollide = false`, `CanQuery = false`, welded to the handle, and a `PointLight` on the
emissive part. `Tool.CanBeDropped = false`.

## Seven landmarks shared by every tool

1. **Grip** — handle centre, `(0, 0, 0)`.
2. **Handle bottom** — `(0, −1.10, 0)`.
3. **Handle top** — `(0, +1.10, 0)`.
4. **Primary body** — the largest silhouette part; see table.
5. **Emitter / business end** — the part that faces the seam or target.
6. **Status light** — emissive part with the tool's colour.
7. **Ground-clearance point** — lowest point when held; must stay above `Y = −1.40`.

## Hero view

Three-quarter front-right with the business end toward the camera. The Hero read is a
short handle under a chunky tool head; the emitter must sit on the +Z face so the player
can see what will touch the seam.

## Turnaround view

Every tool uses the same three orthographic views: front (+Z), side (+X) and top (+Y).
The body table below is the front extent; the side extent is the depth of the primary
body, and the top extent is its footprint plus the status-light offset.

## Exploded structural view

The common **Handle** separates from the tool-specific body along the grip axis. Every
decorative part is welded to the handle, never to another decoration, so an exploded
view has exactly one root and no floating children.

## Seven-point numerical build

1. **Overview** — six `Tool_*` utility tools, each **1.80 × 2.20 × 1.30 studs** at the
   largest silhouette; the drill bit extends the Y extent to 4.45 studs.
2. **Proportions** — handle **24%**, primary body **46%**, emitter **22%**, status light
   **8%** of the silhouette volume.
3. **Parts** — exact BasePart counts: drill **5**, scanner **4**, charge **5**, grapple
   **4**, lantern **4**, flare **3**. Add exactly **1 PointLight** per tool.
4. **Palette** — handles `#1E242E` Metal; structural bodies `#1E293B` / `#475569`;
   emissive cells use the tool colour (`#06B6D4` drill, `#5EEAD4` scanner, `#FFC454`
   charge, `#FFD66E` grapple, `#FFC46C` lantern, `#FF6A3E` flare).
5. **Emissive** — the status part is Neon with a PointLight range 6–10 and brightness
   0.8–2.2; the lantern is the only tool with shadows enabled.
6. **Articulation** — all six are rigid welded assemblies. The drill's visible heat is
   an attribute-driven colour/rate change, not a moving mesh; the charge fuse is a
   server timer, not a client animation.
7. **Conflict rule** — the Hero emitter face wins over any side-view depth or exploded
   offset; the grip stays at `(0, 0, 0)` in every view.

## Drill — Seismic Drill (Lv 4)

- Three views: **front** 1.8 wide body over a 2.6 bit; **side** 1.2 deep, bit angled 45°;
  **top** 1.8 × 1.2 with the cyan heat cell offset **+0.8 X**.
- Body **1.8 × 1.5 × 1.2** at `(0, 1.15, 0.2)`; collar **1.4 × 0.45 × 0.9** at `(0, 0.35, 0.2)`;
  bit **0.5 × 2.6 × 0.5** at `(0, −0.95, 0.2)`; heat cell **0.35 × 0.8 × 0.35** at `(0.8, 1.35, 0.75)`.
- Seven points: grip, bottom, top, body centre, bit tip `(0, −2.25, 0.2)`, cell light, ground
  clearance `(0, −2.25, 0.2)` (the bit may point down while held; it is non-colliding).
- Behavior: a 0.24 s server tick, heat cap **100**, **+7** per tick, **−13** per cool tick.
  Release stops the loop; no client hit claims.

## Scanner — Resonance Scanner (Lv 3)

- **Front** 1.8 wide dish; **side** 0.22 thin disc rotated 90° on Z; **top** 1.8 circle.
- Dish **1.8 × 0.22 × 1.8** at `(0, 1.1, 0.2)`; antenna **0.16 × 2.8 × 0.16** at `(0, 1.9, 0.2)`;
  tip ball **0.6** at `(0, 3.2, 0.2)`.
- Seven points: grip, bottom, top, dish centre, antenna base, tip light, ground clearance.
- Behavior: 58-stud ping, only `Epic` or better, one `Highlight` for 4 s. The response is a
  server attribute `ScannerResult = "material|distance"`; the UI is local.

## Charge — Blasting Charge (Lv 5)

- **Front** three red canisters fanned ±0.65 X; **side** 1.3 tall; **top** three circles with
  the amber timer on top.
- Canisters **0.55 × 1.3 × 0.55** at `(−0.65, 1.2, 0.1)`, `(0, 1.2, 0.1)`, `(0.65, 1.2, 0.1)`;
  timer **0.6 × 0.25 × 0.4** at `(0, 2.0, 0.1)`.
- Seven points: grip, bottom, top, outer canister, timer, charge light, ground clearance.
- Behavior: 2.0 s fuse, 13-stud radius, cracks every active seam in range. The server owns
  the blast; the charge itself is a temporary anchored neon part with a 12-stud light.

## Grapple — Spelunker's Grapple (Lv 6)

- **Front** 0.9 barrel rotated 90°; **side** 2.4 long with a gold hook; **top** barrel and
  spool cross.
- Barrel **0.9 × 2.4 × 0.9** at `(0, 1.2, 0.1)`; spool **1.2 × 0.5 × 1.2** at `(0, 0.8, 0.7)`;
  hook **0.3 × 1.0 × 0.3** at `(0, 2.7, 0.1)`.
- Seven points: grip, bottom, top, barrel centre, spool centre, hook tip, ground clearance.
- Behavior: scans server-owned `GrappleAnchor` parts within 78 studs and applies a 74-stud/s
  impulse plus 26 upward. A local beam is cosmetic; there is no client teleport.

## Lantern — Candela Lantern (Lv 2)

- **Front** 1.3 cage, 1.7 tall; **side** same with a 1.5 cap; **top** 1.3 square.
- Cage **1.3 × 1.7 × 1.3** at `(0, 1.0, 0.1)`; glass **0.9 × 1.2 × 0.9** at same; cap
  **1.5 × 0.25 × 1.5** at `(0, 1.95, 0.1)`.
- Seven points: grip, bottom, top, cage centre, glass centre, cap light, ground clearance.
- Behavior: 30-stud warm `PointLight`, shadows on, no fuel. Equip adds the light to the
  `HumanoidRootPart`; unequip removes it.

## Flare — Flare Launcher (Lv 4)

- **Front** 1.3 tube rotated 90°, orange muzzle forward; **side** 1.0 tall; **top** 1.3 circle
  with the muzzle at `Z = +0.95`.
- Tube **1.3 × 1.0 × 1.3** at `(0, 1.1, 0.2)`; muzzle **0.9 × 0.5 × 0.9** at `(0, 1.1, 0.95)`.
- Seven points: grip, bottom, top, tube centre, muzzle face, muzzle light, ground clearance.
- Behavior: a server-created, non-colliding neon flare with a 28-stud light, 9 s lifetime and
  a sparkle trail. It cannot break a vein; it is a navigation aid.
