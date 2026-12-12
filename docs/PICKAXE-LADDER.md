# Pickaxe ladder

The five tiers, rebuilt from parameters in `tools/blender/pickaxe.py` with Blender 4.5.9. Built and
measured 12 Dec 2026. Not uploaded to Roblox: the `.glb` files are on disk and the owner's word is
what makes them live.

## 1. The ladder

The budget was stated before modelling: 3,000 triangles for Starter up to 8,000 for Void. The real
counts are read from each GLB's own index buffers, not from Blender's tally.

| Tier | Head style | Budget | Triangles | Real share of budget | GLB | Textures |
|------|-----------|--------|-----------|----------------------|-----|----------|
| Starter | blocky pick | 3,000 | **888** | 30% | 228.4 KiB | 2 (1024 colour + 1024 normal) |
| Steel | claw | 4,200 | **1,028** | 24% | 259.1 KiB | 2 |
| Titanium | chisel | 5,400 | **1,076** | 20% | 250.0 KiB | 2 |
| Obsidian | fang | 6,600 | **1,188** | 18% | 306.8 KiB | 2 |
| Void | crystal | 8,000 | **1,408** | 18% | 335.4 KiB | 2 |

All five are well inside their budgets. The whole ladder is under 1,500 triangles per tool, which
is the right side for a phone; the budget is a ceiling, not a target to fill.

## 2. What changes per tier

Only two things decide the read: the head shape and the accent. The handle does not change.

| Tier | Head shape in silhouette | Accent | Where the accent sits |
|------|--------------------------|--------|-----------------------|
| Starter | a flat, blunt bar, slight droop, square tip caps | warm copper | tip caps, plates, gem socket |
| Steel | two long talons that hook down and back, open between | blue steel | hook tips, plates |
| Titanium | one wide flat chisel blade right, a square poll left | teal | cutting lip, plates |
| Obsidian | one long fang curving down-forward, short counter-spike | muted violet | socket, plates, rivets |
| Void | faceted double point, long right and short left, shards on the crown | pale blue-green | shards, plates, socket |

Detail lives only on the head and the grip, as the research asks: riveted cheek plates (2 to 6
pairs by tier), rivets on those plates (3 to 16), a clamp collar under the head, a butt cap and
pommel, a leather grip with five raised bands, and one gem socket on the crown. The shaft itself
is a plain tapered octagon.

Glow: the gem is the only emissive material. Emission strength 2.0, its own material slot, so the
exported asset cannot glow anywhere else.

## 3. What did not change

- **Handle length is identical on all five**: z -2.28 to 1.62, the same two numbers as
  `scripts/blender/build_pickaxes_v2.py`. The swing timing is built around that length.
- **The origin is at (0, 0, 0)** with the shaft along Z, as the old files were, so the grip point
  and the hand offset do not move.
- **The tier names are the ones the game already uses**: Starter, Steel, Titanium, Obsidian, Void.
- **The old models are untouched.** `assets/original/pickaxes/` was read, never written.

## 4. Textures

One 1024 set per tier, baked in Cycles at 1 sample:

- **colour**: a diffuse colour-only bake, so the atlas holds the flat material colour of every
  island and nothing else;
- **normal**: baked from a subdivided copy of the same mesh (one level, 0.006 offset) into the
  tangent-space normal map. The bevel and plate edges show up in it.

Both images are packed into the GLB, which is why each file carries 2 images and 5 materials.

## 5. Proof renders

In `projects/hidden-gems/assets/pickaxes/tiers/`:

- `render-<tier>-15m.png` — 768 square, the whole tool at 15 studs, the distance the research says
  the shape must read from;
- `render-<tier>-arm.png` — head and grip at arm's length, where the plates, rivets and gem live;
- `render-<tier>-silhouette.png` — flat black on white, and `-alpha.png`, the same with a
  transparent background for the sheet;
- `silhouette-sheet.png` — the five alpha silhouettes at **110 px tall** on a real map still
  (`captures/p135/w02-terrace.jpg`), which is the thumbnail test on a busy background.

### Which two silhouettes are closest

The sheet also measures pairwise overlap of the black shapes, the shared area over the union:

| Pair | Overlap |
|------|---------|
| **Starter / Steel** | **0.539** |
| Starter / Void | 0.330 |
| Starter / Titanium | 0.322 |
| Titanium / Obsidian | 0.308 |
| Steel / Void | 0.286 |
| Titanium / Void | 0.277 |
| Starter / Obsidian | 0.239 |
| Steel / Titanium | 0.201 |
| Obsidian / Void | 0.230 |
| Steel / Obsidian | 0.173 |

**Closest are Starter and Steel, at 0.539.** The first Steel pass was a straighter claw and scored
0.456; it was changed to longer, deeper hooks, which made the shape more unlike a bar and pushed
the number up, because the tall talons now sit over the starter's wide head inside the same box.
My own look at the sheet says the two read differently: a flat blunt bar against a tall hooked
peak. The number is reported as measured, not as wanted.

## 6. Limits of this pass

- The renders are Cycles CPU, three per tier, and **no tier has been imported into Studio**, so
  nothing here proves the tool sits in the hand or swings the same.
- The glow is checked by eye in the arm's-length render only; no test reads the material.
- The normal bake has no high-poly sculpt behind it: it carries the bevel and plate edges of the
  same mesh, not hand-sculpted surface detail.
- The head shapes pass the thumbnail test by eye at 110 px. At 60 px the starter and the steel are
  the pair most likely to converge, and that pair should be looked at on a phone before upload.
