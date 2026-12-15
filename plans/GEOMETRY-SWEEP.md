# GEOMETRY SWEEP - BETA only

Master: "floating trees at random, wooden-looking NPCs, and floating bits of world like stray concrete."
Scope: **BETA only.** W02 and W03 are out. This sits after `plans/PICKAXE-VFX-BUILD.md` and before `plans/FIRST-30-SECONDS.md`.
No game code. The first pass is a list. Nothing is deleted until Master says what goes.

## 1. A finder, not a guess

`scripts/geometry_sweep.py` reads a Play parts export (`parts.json`) and prints one line per fault:
`FullName | x,y,z | sx,sy,sz | reason`
It reports four categories, in this order:

| # | category | exact test |
| --- | --- | --- |
| 1 | `FLOATING` | Visible part (`Transparency < 1`). Cast down 300 studs from its bottom centre, ignoring itself and its model. No hit, and no other visible part within 4 studs of its bounding box on any side. |
| 2 | `INSIDE_ODD_ANGLE` | `workspace:GetPartsInPart(part)` returns another visible part, and the part's `CFrame.UpVector:Dot(Vector3.yAxis) < 0.996` (more than 5° off upright). |
| 3 | `OUTSIDE_PLAY_AREA` | Part centre is outside the town box `(3200, -10, 250)` to `(4800, 120, 1200)` and outside the mine box `Config.nodeArea` `(3935, -143, 296)` to `(4255, -77, 635)`. |
| 4 | `WOOD_NPC` | Model under `TownFolk`, `DeepWellGirls`, `Mundane_Lion` or named `Person_*`/`Girl_*`; has a `Humanoid`; every `BasePart` material is `Wood`, `WoodPlanks` or `Log`. |

The finder also prints `TOTAL <n>` and one count per category. It writes `captures/geometry-sweep/BETA-<date>.md`.

## 2. The rules it must not break

- Ores, seams, `Config`, the cards, the dialogue text, the travel doors, the spawn, the HUD and anything Boofy built are read-only.
- No delete on the first pass. The finder only lists. Master says what goes.
- No `src` edit and no save from this plan. The build chat runs the finder in Play and posts the list.
- W02 and W03 are out of scope.

## 3. The order of work

1. **Floating trees.** 39 spots, about 7 parts each = 273 parts touched. Cost: 0 parts added or removed; move each base to the ground. A canopy with no trunk is removed (1 part).
2. **Strays outside the play area.** Cost: 0 new parts; each removal subtracts its own part count. The finder prints the count before any delete.
3. **Wooden NPCs.** 12 rigs. Remove: 0 new parts, subtract the current count. Replace with a standard R15 body: 15 parts per rig, 180 parts for 12.

## 4. The proof

- Count before and after: `FLOATING <n>`, `INSIDE_ODD_ANGLE <n>`, `OUTSIDE_PLAY_AREA <n>`, `WOOD_NPC <n>`, `TOTAL <n>`.
- One player-view frame of a tree standing on ground where it floated, with the old position and new base y printed.
- Part count before and after: `parts before <n>`, `parts after <n>`, `added <n>`, `removed <n>`, `moved <n>`; no unexplained loss.
- Re-run the finder after the fix; the same categories must read 0, except any Master keeps.

## 5. Who owns what

- **Build chat:** writes and runs the finder, fixes the wooden NPCs, posts the list and the proof.
- **Boofy:** fixes the floating trees and the strays outside the play area; his map parts and anything he built are never edited by us.
- **Master:** says which listed parts go, which stay, and whether a wooden NPC is replaced or removed. No delete before his word.
