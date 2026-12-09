# Starter and Tiered Pickaxes

Status: **authored before geometry.** Runtime owner: `src/server/Pickaxe.luau`.
Tier data owner: `src/shared/ToolCatalog.luau`. Original mesh source:
`scripts/blender/build_pickaxes.py`; outputs: `assets/original/pickaxes/`.

This sheet replaces the old one-mesh, recoloured ladder. Each tier is a separate original
Blender mesh with a distinct silhouette, a shared grip contract and a shared hit VFX
socket. The old block primitives remain only as a load-failure fallback.

## Shared contract

- Overall length: **3.9 studs** along Y.
- Bounding box: **1.8 (X) × 3.9 (Y) × 0.85 (Z)** maximum.
- Handle axis: Y. Head faces **+Z** (the seam side). Front view is +Z.
- Grip centre: `(0, -0.35, 0.05)`.
- Handle bottom: `(0, -1.70, 0.05)`. Head collar: `(0, 1.02, 0.05)`.
- Head centre: `(0, 1.28, 0.18)`. Pick tip is the +X point of the blade.
- `Tool.Grip = CFrame.new(0, -0.35, 0.05) * CFrame.Angles(math.rad(-14), 0, math.rad(-8))`.
- Collision: none. `CanCollide = false`, `CanQuery = false`, `CanTouch = false`.
- Root: invisible `Handle` (0.3 × 2.6 × 0.3) welded to one mesh. `CanBeDropped = false`.
- VFX socket: `Head` position + `(0, 0.15, 0.12)`. PointLight range **4 + level × 0.35**;
  brightness **0.18 + level × 0.035**. One `ParticleEmitter` (sparkle motes).
- Trail: one `Trail` from grip to head while swinging; no server part.
- LOD: one mesh at 0–45 studs; the server keeps the same Tool at all distances. No second
  art swap is claimed.
- Anchor: the Hero view is ground truth. A turnaround or exploded discrepancy loses.

## Three-part presentation

| View | What it must show |
| --- | --- |
| Hero | three-quarter front-right; wrapped grip, curved blade, coloured core at the collar |
| Turnaround | orthographic front (+Z), side (+X), top (+Y); three narrow silhouettes |
| Exploded | handle, collar, head, counterweight, crystal core and grip wrap separated on Y |

## Tier 1 — Starter Forged Pickaxe

- Role: the first tool; readable at spawn; one warm amber core.
- Dimensions: **1.7 × 3.9 × 0.8**.
- Proportions: handle 58%, head 32%, collar/core 8%, wrap 2%.
- Parts: 1 handle, 1 forged crescent head, 1 collar, 1 amber core, 1 counterweight,
  3 grip bands. **8 mesh islands**, one merged mesh, one material per colour.
- Palette: iron `#8C969E`; dark iron `#4B555D`; leather `#6B4B32`; core `#F2B35C`;
  edge `#DDE6EA`.
- Hero read: broad, slightly asymmetric crescent; the core sits above the fist.
- Landmarks: grip `(0,-0.35,0.05)`, bottom `(0,-1.70,0.05)`, head `(0,1.28,0.18)`,
  tip `(0.95,1.26,0.18)`, counterweight `(-0.78,1.22,0.18)`, core `(0,0.92,0.28)`,
  VFX `(0,1.43,0.3)`.

## Tier 2 — Hardened Steel Pickaxe

- Role: first upgrade; cleaner industrial silhouette.
- Dimensions: **1.75 × 3.9 × 0.82**.
- Proportions: handle 55%, head 35%, riveted cheeks 6%, core 4%.
- Parts: 1 handle, 1 narrow steel head, 2 cheek plates, 4 rivets, 1 steel collar,
  1 blue-white core, 1 butt cap. **11 mesh islands**.
- Palette: steel `#AAB8C6`; dark steel `#53616D`; leather `#523E2E`; core `#8DE7FF`;
  edge `#F0F6FA`.
- Hero read: narrower blade than Tier 1, with two cheek plates catching the light.
- Landmarks: same shared grip and head; tip `(1.0,1.28,0.18)`, butt `(-0.82,1.24,0.18)`.

## Tier 3 — Titanium Pickaxe

- Role: precision tool; light, swept silhouette.
- Dimensions: **1.85 × 3.9 × 0.78**.
- Proportions: handle 50%, swept head 38%, hollow spine 7%, core 5%.
- Parts: 1 slim handle, 1 swept blade with a hollow spine, 1 pointed counter-spike,
  1 titanium collar, 1 cyan core, 4 grip bands. **9 mesh islands**.
- Palette: titanium `#C8D8E4`; shadow `#6E8597`; wrap `#31414C`; core `#50E2F5`;
  edge `#FFFFFF`.
- Hero read: long upper curve and a shorter, sharp back spike; the lightest of the five.
- Landmarks: tip `(1.1,1.3,0.13)`, back spike `(-0.95,1.34,0.13)`, core `(0,0.96,0.3)`.

## Tier 4 — Obsidian Pickaxe

- Role: heavy ceremonial tool; volcanic glass and brass.
- Dimensions: **2.0 × 3.95 × 0.9**.
- Proportions: handle 48%, broad head 40%, brass bindings 7%, rune core 5%.
- Parts: 1 thick handle, 1 broad obsidian head, 2 brass jaw plates, 1 brass collar,
  1 violet rune core, 1 claw counterweight, 3 wrapped bands. **9 mesh islands**.
- Palette: obsidian `#3B2E57`; purple edge `#8A6BE8`; brass `#C69A55`; wrap `#211A2B`;
  core `#B78CFF`.
- Hero read: widest head, visible brass jaws and a downward claw; heavier at the tip.
- Landmarks: tip `(1.15,1.22,0.18)`, claw `(-1.0,1.1,0.18)`, core `(0,0.88,0.32)`.

## Tier 5 — Void-Forged Pickaxe

- Role: endgame; floating core and split counterweight.
- Dimensions: **2.1 × 4.0 × 0.95**.
- Proportions: handle 45%, split blade 42%, floating core 8%, void trim 5%.
- Parts: 1 void-alloy handle, 2 asymmetric blade halves, 1 floating cyan core,
  1 split counterweight, 1 collar ring, 4 void bands. **9 mesh islands**.
- Palette: void `#131A2A`; edge `#3FE7F2`; trim `#7B61FF`; wrap `#0D1220`; core `#A8FFF9`.
- Hero read: split head with a visible gap; the core appears suspended in the gap.
- Landmarks: tip `(1.18,1.34,0.18)`, back tip `(-1.03,1.2,0.18)`, core `(0,1.05,0.25)`.

## Progression and VFX

| Tier | Pickaxe level | Damage | Swing trail colour | Core behaviour |
| --- | --- | --- | --- | --- |
| Starter | 1 | 1.00 | amber | low pulse |
| Hardened Steel | 3 | 1.35 | pale blue | steady pulse |
| Titanium | 6 | 1.80 | cyan | fast pulse |
| Obsidian | 9 | 2.40 | violet | ember motes |
| Void-Forged | 12 | 3.20 | cyan-violet | floating core + sparkle |

- The server selects the mesh by `ToolCatalog.pickaxe_tier(level)`.
- If that mesh fails to load, the tier's **distinct fallback silhouette** is built from
  primitives: crescent, cleaver, swept drill, broad juggernaut, split void head. The old
  one-size block pickaxe is removed as the only fallback.
- On hit: Trail/particle burst are client-local; the server owns damage, cooldown, range
  and line-of-sight. Swing animations remain the server-selected default slash plus the
  client's authored `PickaxeAnimator` arc until custom keyframes are uploaded.

## Conflict resolution

The Hero view fixes the blade curve, grip and core. The turnaround must fit inside the
bounding box. The exploded view is illustrative only and may not change the grip point or
the +Z seam face.
