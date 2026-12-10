# Starter and Tiered Pickaxes

Status: **v61 — rebuilt from this sheet, then re-rendered and inspected.** Runtime owner:
`src/server/Pickaxe.luau`. Tier data owner: `src/shared/ToolCatalog.luau`. Original mesh
source: `scripts/blender/build_pickaxes.py`; outputs: `assets/original/pickaxes/`.

The v60 set extruded one crescent outline into a slab. At hero angle it read as a grey
axe head on a ribbed pole, its emissive core blew out to a white sheet, and the in-game
grip tilted the head above the camera, so a player saw only the shaft. v61 models each
head as a **lofted forged pick** (a tapered point on −Z, a short flat adze on +Z) with a
socket collar, a leather sleeve under a spiralled cord wrap, and a small inset gem in a
dark bezel.

## Shared contract

- Overall length: **3.90 studs** along Y. Authored Z bounds are −2.28 to +1.62, so the
  export needs no scale guess. Measured heights: 3.870–3.900 (see the per-tier table).
- Bounding box per tier: **0.419–0.423 (X) × 1.56–1.80 (Y) × 3.87–3.90 (Z)**. The
  runtime still scales the longest extent to 3.90.
- Handle axis: Y. The pick point faces **−Z** (the swing plane); the flat adze faces
  **+Z**. The broad blade faces are X.
- Grip centre: `(0, -0.35, 0.05)`.
- Handle bottom: `(0, -2.28, 0.05)`. Head collar: `(0, 1.04, 0.05)`.
- Head centre: `(0, 1.36, 0.00)`. Pick tip: `(0, 1.20, -1.12)` on the starter, up to
  `(0, 1.19, -1.26)` on the Void-Forged.
- `Tool.Grip = CFrame.new(0, -0.35, 0.05) * CFrame.Angles(math.rad(-34), math.rad(6), math.rad(-8))`
  (v61). The v60 tilt of −18° kept the 1.3-stud head above the camera; −34° brings the
  forged head into the lower right of the frame and leaves the hand on the wrap.
- Collision: none. `CanCollide = false`, `CanQuery = false`, `CanTouch = false`.
- Root: invisible `Handle` (0.23 × 3.28 × 0.23) welded to the imported mesh.
  `CanBeDropped = false`.
- VFX socket: the imported part with the highest centre is renamed `Head`. PointLight
  range **4 + level × 0.35**; brightness **0.18 + level × 0.035**. One `ParticleEmitter`
  (sparkle motes).
- Trail: one client `Trail` from the grip to the head, enabled only during a swing.
- LOD: one mesh at 0–45 studs; the server keeps the same Tool at all distances. No second
  art swap is claimed.
- Anchor: the Hero view is ground truth. A turnaround or exploded discrepancy loses.

## Three-part presentation

| View | What it must show |
| --- | --- |
| Hero | three-quarter front-right; the curved pick point, the adze, the cord wrap and the gem |
| Turnaround | orthographic front (−Z), side (+X), top (+Y); three narrow silhouettes |
| Exploded | handle, sleeve, wrap cord, collar, pick arm, adze arm, gem and bezel separated on Y |

## 1. Overview and footprint

| Tier | Level | Dimensions X × Y × Z | Triangles | Materials |
| --- | ---: | --- | ---: | ---: |
| Starter Forged | 1 | 0.419 × 1.56 × 3.900 | 1,268 | 6 |
| Hardened Steel | 3 | 0.437 × 1.69 × 3.890 | 1,452 | 6 |
| Titanium | 6 | 0.419 × 1.78 × 3.870 | 1,376 | 6 |
| Obsidian | 9 | 0.419 × 1.59 × 3.900 | 1,476 | 6 |
| Void-Forged | 12 | 0.419 × 1.80 × 3.895 | 1,312 | 6 |

Measured by re-importing every GLB into a clean Blender scene (`PICKAXE_ROUNDTRIP`).

## 2. Proportions (share of the 3.90-stud height)

- Shaft and cord wrap: **82%** (−2.28 to +0.93).
- Forged head arms and tips: **13%** (+1.10 to +1.62).
- Socket collar, bezel and gem: **4%** (+0.93 to +1.15).
- Butt cap and rings: **1%** (−2.28 to −2.06).

## 3. Parts list and counts (before the join)

Every tier: 1 handle, 1 leather sleeve, 13 spiral wrap bands, 2 wrap collars, 1 butt cap,
1 butt ring, 1 socket collar, 1 collar ring, 1 pick arm, 1 adze arm, 1 pick tip, 1 adze
tip, 1 gem bezel, 1 gem, 1 rune ring = **29 build parts**.

| Tier | Extra hardware | Build parts | Joined mesh |
| --- | --- | ---: | --- |
| Starter | none | 29 | 1 mesh, 6 materials |
| Hardened Steel | 2 cheek plates, 8 rivets | 39 | 1 mesh, 6 materials |
| Titanium | 8 swept cheek plates, 1 spine rail | 38 | 1 mesh, 6 materials |
| Obsidian | 2 brass jaws, 8 rivets, 2 rune bars | 41 | 1 mesh, 6 materials |
| Void-Forged | 2 void jaws, 1 notch, 1 floating gem | 33 | 1 mesh, 6 materials |

## 4. Palette (hex, from the Blender materials)

| Tier | Body | Edge | Leather | Cord wrap | Accent | Gem (emissive) |
| --- | --- | --- | --- | --- | --- | --- |
| Starter | `#8C9499` | `#E0EBF0` | `#4F3321` | `#3D261A` | `#C2852E` | `#F5B25C` |
| Hardened Steel | `#8FA1B0` | `#F0F7FF` | `#453326` | `#332921` | `#758C9E` | `#8CE6FF` |
| Titanium | `#B8CFE3` | `#FFFFFF` | `#29404A` | `#1F3038` | `#80B2CC` | `#4CE0F5` |
| Obsidian | `#36294F` | `#8C6EE3` | `#211A26` | `#1C1421` | `#BD8C40` | `#B57DF5` |
| Void-Forged | `#0F1424` | `#40E0F2` | `#0D121C` | `#0A0D17` | `#754FD4` | `#9EF2FF` |

Material recipe: body metallic 0.55 / roughness 0.40; edge metallic 0.75 / roughness
0.18; leather roughness 0.86; cord roughness 0.92; accent metallic 0.82; gem emission
strength **0.7** (v60 used 2.4–2.8, which clipped to white under AgX).

## 5. Glow, particles and emissive parts

- Gem: one octahedral crystal, apexes on X, Y and Z, size 0.12–0.16 studs. It sits in a
  forward-facing dark bezel disc (radius 0.14, depth 0.06) at the collar mouth, so it
  reads as an inset stone instead of a sheet.
- Rune ring: one thin emissive disc (radius 0.196, depth 0.028) at z 0.94, in the gem
  colour; it lights the collar from below.
- In game: `PointLight` and sparkle `ParticleEmitter` are added by `Pickaxe.luau` on the
  `Head` part, so the glow survives a material-only import.
- The Void-Forged tier adds a second, smaller gem (`FloatingCore`) above the notch.

## 6. Moving and articulated assemblies

- Root: the invisible `Handle`.
- Every other part: `WeldConstraint` to the handle. No Motor6D, no constraint limits.
- The swing is the client `PickaxeAnimator`: `Mining.swing_pose(phase, variant)` writes
  `Tool.Grip` and a `Trail` runs from grip to head while the swing is inside its window.
- The fallback silhouette (asset load failure) is a lofted 16-segment pick plus a
  4-segment adze, a collar, a sleeve and a wrap, all welded to the handle. It never
  builds the old six-box crescent.

## 7. Conflict resolution rule

The Hero view defines the pick curve, the grip and the gem position. The turnaround must
fit inside the 2.10 × 0.95 stud budget. The exploded view is illustrative and may not move
the grip point or the −Z pick face.

## Tier notes

- **Starter Forged** — compact, thick iron. Pick reaches −1.12 with a 0.026 half-width tip;
  short 0.44 adze. Amber gem. Hand-forged, blunt, forgiving read.
- **Hardened Steel** — narrower body (0.100 half-width at the socket), longer pick at
  −1.20, two riveted cheek plates and a 0.48 adze. Ice-blue gem.
- **Titanium** — the longest, thinnest sweep: pick at −1.28, 0.082 half-width at the
  socket, eight swept cheek plates and a spine rail. Cyan gem.
- **Obsidian** — the broadest blade (0.150 half-width), thick 0.26 head, brass jaws and
  two emissive rune bars. Violet gem.
- **Void-Forged** — asymmetric: pick at −1.26, 0.54 adze, two void jaws, a notch and a
  floating cyan gem above the collar.

## Progression and VFX

| Tier | Level | Damage | Swing trail colour | Core behaviour |
| --- | ---: | ---: | --- | --- |
| Starter | 1 | 1.00 | amber | low pulse |
| Hardened Steel | 3 | 1.35 | pale blue | steady pulse |
| Titanium | 6 | 1.80 | cyan | fast pulse |
| Obsidian | 9 | 2.40 | violet | ember motes |
| Void-Forged | 12 | 3.20 | cyan-violet | floating gem + sparkle |

The server selects the mesh by `ToolCatalog.pickaxe_tier(level)`. On hit, the Trail and
particles are client-local; the server owns damage, cooldown, range and line of sight.
