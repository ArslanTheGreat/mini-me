# BETA: the nine floor parts loose at the Workspace root

Found 12 Dec 2026 in Play. Nine large floor parts sit as direct children of `Workspace` instead of
inside a folder. They are not floating and they are not chibi or mine parts: they are the town floor
patches and kerbs that fill holes in `HG_Town_G0`.

| part | position x, y, z | size x.y.z |
| --- | --- | --- |
| `HG_PromenadePocketFill` | 4475.0, 5.9, 846.0 | 50.0 x 11.9 x 150.0 |
| `HG_GateTerrace` | 4830.5, 12.4, 800.0 | 99.0 x 5.1 x 176.0 |
| `HG_TownFloorPatch_East` | 4492.5, -1.0, 840.0 | 105.0 x 2.0 x 130.0 |
| `HG_TownFloorPatch_Cutting` | 3607.0, -1.0, 772.0 | 96.0 x 2.0 x 66.0 |
| `HG_TownFloorPatch_South_2` | 4405.5, -1.0, 878.5 | 79.0 x 2.0 x 53.0 |
| `HG_TownFloorPatch_South` | 4327.0, -1.0, 878.5 | 54.0 x 2.0 x 53.0 |
| `HG_TownFloorPatch_Seam` | 4422.0, -1.0, 850.0 | 46.0 x 2.0 x 44.0 |
| `HG_TownFloorPatch_South_3` | 4360.0, -1.0, 859.0 | 12.0 x 2.0 x 14.0 |
| `HG_MarketStairKerb` | 4439.0, 0.0, 769.0 | 6.0 x 0.8 x 11.0 |

## The rule for all nine

Adopt, never delete. One move each:

1. Parent it to `Workspace.HG_Town_G0` (the folder the rest of the town floor lives in).
2. Rename it `HG_Floor_<what it is>`: `HG_Floor_PromenadePocket`, `HG_Floor_GateTerrace`,
   `HG_Floor_PatchEast`, `HG_Floor_PatchCutting`, `HG_Floor_PatchSouth2`, `HG_Floor_PatchSouth`,
   `HG_Floor_PatchSeam`, `HG_Floor_PatchSouth3`, `HG_Floor_MarketKerb`.
3. Keep size, position, colour and material exactly as they are. Nothing moves. A floor that moves
   makes a hole.
4. `Anchored = true`, `CanCollide = true` stay as they are.

## The check before the save

- `Workspace` has **0** loose `HG_` parts at the root.
- The town's `Workspace` part count is unchanged: moving a part into a folder changes no count.
- Walk the promenade and the market stair once, because these are floor parts. The walk must still
  pass with no stall and no riser over 2.

## Not done yet

The list is measured. The move and the save are next, and they need the save lock.
