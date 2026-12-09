# Orin

**Family:** `character`  **Source roster:** `Wayfarers`  **Runtime owner:** `LivingWorld.luau`  **Role:** Cartographer of the Cairn  **Meshable:** `yes`

## Hero view

Three-quarter front of Orin, Cartographer of the Cairn. A hooded 8.6-stud silhouette with a hooded cartographer and staff, a staff orb and a small halo; the face and accent are readable at 100 studs and the base never traps the player.

## Turnaround view

Front 5.8, side 5.8, top 5.8; the staff and satchel stay outside the robe but inside the base footprint.

## Exploded structural view

Base, robe, torso, sash, collar, head, hood, eyes, arms, hands, rune, satchel, staff, orb, halo and prompt.

## Seven-point numerical build

1. **Overview and bounding box.** 5.80 wide x 8.60 high x 5.80 deep studs; 23 authored parts; source Wayfarers; runtime LivingWorld.luau.
2. **Proportions.** robe 43%, torso 28%, head/hood 22%, staff 7%
3. **Complete parts count.** 23 authored parts. Features: hooded robe, hooded cartographer and staff, halo, staff orb, dialogue prompt.
4. **Palette and material.** primary #40524A RGB (64, 82, 74); accent #FFD66E RGB (255, 214, 110); material follows the runtime owner and must keep contrast at mobile size.
5. **Glow, emissive and particle nodes.** staff PointLight 16 studs at 1.6; eyes and rune Neon
6. **Moving and articulated assemblies.** idle bob and sway; server-owned dialogue state
7. **Conflict resolution.** The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that moves the pivot, changes the interaction socket or breaks the authored silhouette loses to the Hero view.

## Mesh block

- Kind: `character`
- Size: **5.80 × 8.60 × 5.80 studs**
- Colours: #40524A; #FFD66E
- Features: hooded robe, hooded cartographer and staff, halo, staff orb, dialogue prompt
- Meshable: `true`

## Collision and LOD

- Collision: non-collidable character; anchored root
- LOD: full body under 75 studs; hood and staff orb beyond
- Pivot: base ground contact

## Verification rule

The Hero view is absolute ground truth. A Turnaround, Exploded or numeric value that
disagrees with it loses. The sheet is generated from `assets/forge/catalog.json`; edit
the seed in `scripts/world_forge/build_catalog.py`, then regenerate.
