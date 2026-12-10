# Starter and Tiered Pickaxes

Status: **authored before geometry.** Runtime owner: `src/server/Pickaxe.luau`.
Tier data owner: `src/shared/ToolCatalog.luau`. Original mesh source:
`scripts/blender/build_pickaxes.py`; outputs: `assets/original/pickaxes/`.

This sheet replaces the old one-mesh, recoloured ladder. Each tier is a separate original
Blender mesh with a distinct silhouette, a shared grip contract and a shared hit VFX
socket. The old block primitives remain only as a load-failure fallback.

## Shared contract

- Overall length: **3.9 studs** along Y. The authored GLB is 3.91; the runtime scales the
  longest extent to 3.9.
- Bounding box: **0.60 (X) × 2.08 (Y) × 3.91 (Z)** maximum; the runtime scales the
  longest extent to 3.9.
- Handle axis: Y. The pick point faces **−Z** (the swing plane); the counterweight faces
  **+Z**. The flat blade faces are X.
- Grip centre: `(0, -0.35, 0.05)`.
- Handle bottom: `(0, -2.28, 0.05)`. Head collar: `(0, 1.04, 0.05)`.
- Head centre: `(0, 1.32, 0.00)`. Pick tip: `(0, 1.18, -1.08)`.
- `Tool.Grip = CFrame.new(0, -0.35, 0.05) * CFrame.Angles(math.rad(-18), 0, math.rad(-4))`.
- Collision: none. `CanCollide = false`, `CanQuery = false`, `CanTouch = false`.
- Root: invisible `Handle` (0.23 × 3.28 × 0.23) welded to one mesh. `CanBeDropped = false`.
- VFX socket: `Head` position + `(0, 0.15, 0.12)`. PointLight range **4 + level × 0.35**;
  brightness **0.18 + level × 0.035**. One `ParticleEmitter` (sparkle motes).
- Trail: one `Trail` from grip to head while swinging; no server part.
- LOD: one mesh at 0–45 studs; the server keeps the same Tool at all distances. No second
  art swap is claimed.
- Anchor: the Hero view is ground truth. A turnaround or exploded discrepancy loses.

## Three-part presentation

| View | What it must show |
| --- | --- |
| Hero | three-quarter front-right; wrapped grip, forward crescent, coloured core at the collar |
| Turnaround | orthographic front (−Z), side (+X), top (+Y); three narrow silhouettes |
| Exploded | handle, collar, crescent, counterweight, crystal core and grip wrap separated on Y |

## Tier 1 — Starter Forged Pickaxe

- Role: the first tool; readable at spawn; one warm amber core.
- Dimensions: **0.458 × 2.08 × 3.91**.
- Proportions: handle 84%, crescent 13%, collar/core 2%, wrap 1%.
- Parts: 1 handle, 1 forged crescent, 1 edge outline, 1 collar, 1 amber core, 1 butt cap,
  3 grip bands. **9 mesh islands**, one merged mesh, one material per colour.
- Palette: iron `#8C969E`; dark iron `#4B555D`; leather `#6B4B32`; core `#F2B35C`;
  edge `#DDE6EA`.
- Hero read: broad, slightly asymmetric crescent; the core sits above the fist on the seam
  side.
- Landmarks: grip `(0,-0.35,0.05)`, bottom `(0,-2.28,0.05)`, head `(0,1.32,0)`,
  tip `(0,1.18,-1.08)`, counterweight `(0,1.22,1.00)`, core `(0,0.96,-0.30)`,
  VFX `(0,1.43,0.3)`.

## Tier 2 — Hardened Steel Pickaxe

- Role: first upgrade; cleaner industrial silhouette.
- Dimensions: **0.53 × 2.08 × 3.91**.
- Proportions: handle 82%, crescent 14%, riveted cheeks 3%, core 1%.
- Parts: 1 handle, 1 narrow steel crescent, 1 edge outline, 2 cheek plates, 8 rivets,
  1 steel collar, 1 blue-white core, 1 butt cap, 3 grip bands. **19 mesh islands**.
- Palette: steel `#AAB8C6`; dark steel `#53616D`; leather `#523E2E`; core `#8DE7FF`;
  edge `#F0F6FA`.
- Hero read: narrower crescent than Tier 1, with two cheek plates catching the light.
- Landmarks: same shared grip and head; tip `(0,1.20,-1.06)`, butt `(0,1.24,0.98)`.

## Tier 3 — Titanium Pickaxe

- Role: precision tool; light, swept silhouette.
- Dimensions: **0.45 × 2.08 × 3.91**.
- Proportions: handle 80%, swept crescent 16%, hollow spine 3%, core 1%.
- Parts: 1 slim handle, 1 swept crescent, 1 edge outline, 8 swept cheek plates,
  1 titanium collar, 1 cyan core, 1 butt cap, 3 grip bands. **17 mesh islands**.
- Palette: titanium `#C8D8E4`; shadow `#6E8597`; wrap `#31414C`; core `#50E2F5`;
  edge `#FFFFFF`.
- Hero read: long front point and a shorter, sharp back point; the lightest of the five.
- Landmarks: tip `(0,1.16,-1.14)`, back `(0,1.24,0.92)`, core `(0,0.96,-0.30)`.

## Tier 4 — Obsidian Pickaxe

- Role: heavy ceremonial tool; volcanic glass and brass.
- Dimensions: **0.60 × 2.08 × 3.91**.
- Proportions: handle 78%, broad crescent 16%, brass bindings 4%, rune core 2%.
- Parts: 1 thick handle, 1 broad obsidian crescent, 1 edge outline, 2 brass jaw plates,
  8 rivets, 1 brass collar, 1 violet rune core, 1 butt cap, 3 grip bands. **19 mesh islands**.
- Palette: obsidian `#3B2E57`; purple edge `#8A6BE8`; brass `#C69A55`; wrap `#211A2B`;
  core `#B78CFF`.
- Hero read: widest crescent, visible brass jaws and a heavier front point.
- Landmarks: tip `(0,1.18,-1.10)`, claw `(0,1.20,1.02)`, core `(0,0.96,-0.30)`.

## Tier 5 — Void-Forged Pickaxe

- Role: endgame; floating core and split crown.
- Dimensions: **0.53 × 2.08 × 3.91**.
- Proportions: handle 76%, split crescent 18%, floating core 4%, void trim 2%.
- Parts: 1 void-alloy handle, 1 split crescent with a V-notch, 1 edge outline,
  2 void jaw plates, 1 floating cyan core, 1 collar ring, 1 butt cap, 3 grip bands.
  **11 mesh islands**.
- Palette: void `#131A2A`; edge `#3FE7F2`; trim `#7B61FF`; wrap `#0D1220`; core `#A8FFF9`.
- Hero read: a V-notch at the top centre with the core suspended in front of it.
- Landmarks: tip `(0,1.18,-1.10)`, back tip `(0,1.22,1.00)`, core `(0,1.34,-0.30)`.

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
  primitives: a six-segment forward crescent, a collar, a butt cap, three grip bands and a
  front Neon core. The old one-size block pickaxe is removed as the only fallback.
- On hit: Trail/particle burst are client-local; the server owns damage, cooldown, range
  and line-of-sight. Swing animations remain the server-selected default slash plus the
  client's authored `PickaxeAnimator` arc until custom keyframes are uploaded.

## Conflict resolution

The Hero view fixes the crescent curve, grip and core. The turnaround must fit inside the
bounding box. The exploded view is illustrative only and may not change the grip point or
the −Z pick face.
