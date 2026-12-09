# Abyssal Warden

**Family:** `boss`  **Source roster:** `CinderCore`  **Runtime owner:** `CinderCore.build_warden`  **Role:** Molten Abyssal Core dormant boss landmark  **Meshable:** `yes`

## Hero view

Three-quarter front-left from the arena approach. A broad basalt torso, a magma chest crystal and two bright eyes dominate; the head juts one stud forward so the eyes catch the chest light.

## Turnaround view

Front 24 x 34, side 10 x 34, top 24 x 10; shoulders wider than hips.

## Exploded structural view

Torso, chest crystal, head, eye left/right, arm left/right, leg left/right, chest light.

## Seven-point numerical build

1. **Overview and bounding box.** 24.00 wide x 34.00 high x 10.00 deep studs; 9 authored parts; source CinderCore; runtime CinderCore.build_warden.
2. **Proportions.** torso 48%, head 16%, arms 22%, legs 12%, chest/eyes 2%
3. **Complete parts count.** 9 authored parts. Features: broad torso, magma chest crystal, two eyes, hanging arms, arena ground.
4. **Palette and material.** primary #302C30 RGB (48, 44, 48); accent #FF582E RGB (255, 88, 46); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** chest PointLight range 22, brightness 1.6; both eyes Neon
6. **Moving and articulated assemblies.** none until the server entrance; all nine parts anchored
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `boss`
- Size: **24.00 × 34.00 × 10.00 studs**
- Colours: #302C30; #FF582E
- Features: broad torso, magma chest crystal, two eyes, hanging arms, arena ground
- Meshable: `true`

## Collision and LOD

- Collision: anchored landmark; no client damage path
- LOD: full statue under 120 studs; torso and eyes beyond
- Pivot: arena ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
