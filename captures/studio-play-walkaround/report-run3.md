# Studio Play map walk-around — run 3 addendum (2026-12-18, TahaLaptop)

Place `102583151469622` (BETA), real Studio Play through the local bridge (`http://127.0.0.1:8788`,
token localfix). No save, no publish. BETA stays saved v828, published v681. Frames in `run3/`.

Master's order: all mine work stopped. No mine mouth, no mine interior, no dark tier, no seam
colour, no Grade III seam, no seam payout or PhysicalMining check. The uncommitted mine edits
(VillageCavern seamColor in both copies, test pins in `test_light_pass3.py`, `test_mine_light.py`,
`test_light_mood.py`, and the seam tone test in `test_deep_gates.py`) were dropped. The place
VillageCavern source was pushed again from the repo so the place seam colours match the repo.

## Fixed and checked in Play (non-mine)

| Item | Fix | Play proof |
| --- | --- | --- |
| Ring Gate of the Deep descend prompt dead | New `DeepGates.luau` (BETA + map, byte-identical) wires `DescendPrompt` and `AscendPrompt`, sets `HG_DeepGateAt` once before the move and clears it after 0.25 s, lowers `Workspace.FallenPartsDestroyHeight` to -2000 at runtime, and calls `RequestStreamAroundAsync` before the move. `VillageCavern.start` starts it after `TravelDoors` in both copies. | Real E press at the top gate: pos `3995.0,-987.1,-16.0`, parts 7, toast "You pass through the Ring Gate and descend to the Gloaming Reach." (`w-gloaming-gate.jpg`). Real E press at the deep gate: pos `4130.0,3.1,759.9`, parts 7, toast "You pass through the Ring Gate and climb back to the surface." (`w-gate-top.jpg`). FallSave "deep gate" log count 1 per travel, no per-frame spam. |
| FallSave deep gate branch missing in place | Repo `FallSave.luau` (already has the `HG_DeepGateAt` branch) pushed to the place and read back OK. | Same two gate travels above; no pull-back, no body-part loss. |

## Spots walked / checked this run

All positions were stable after 1.8 s (no fall-through, no snap-back):

- Town / plaza at spawn: `4019.1,3.6,795.0` (`w-town.jpg`). Town, houses, beams board, travel prompt to Hollow Lanterns visible.
- Vault: `4354.0,-115.0,1112.0` (`w-vault.jpg`). Vault interior, purple crystals, "The Mine" prompt visible.
- Deep hall: `4095.0,-77.0,599.8` (`w-deep-hall.jpg`). Hall, stairs, railings, "NEXT: DARK BASALT 0/10" header.
- Hollow rings: `3440.9,46.0,561.6` (`w-hollow-rings.jpg`). Ring structure, surface day sky.
- Great Tree: `4103.6,15.6,786.5` (`w-great-tree.jpg`). Landing and stairs, day sky.
- Lost Meridian portal: `4016.1,3.6,815.9` (`w-lost-meridian.jpg`). Portal frame "LOST MERIDIAN" and purple orb visible.
- Ring Gate top and deep arrival: see table above.

## Seen in Play (not fixed here)

- **Mica Vale card overlap (HUD, Boofy files):** the floating card covers the right side of the FOLLOW THE BEAMS board in town (`w-town.jpg`) and the right side of the Lost Meridian portal (`w-lost-meridian.jpg`). Already logged on `BOARD-BOOFY.md`; logged again with these frames.
- **Deep hall:** a bright yellow glowing cube sits at the character's waist, and two thin outline shapes float in the air at upper left (`w-deep-hall.jpg`). Not confirmed as a fault; noted for the owner.
- **Pale stone at spawn/noon:** unchanged (the seam colour tone-down was dropped with the mine work).
- **Pickaxe shape:** the Copper Pickaxe in hand is still a plain block on a stick (see ToolMeshes note below).

## ToolMeshes.starter in Studio (already checked before the stop order)

`ReplicatedStorage.ToolMeshes` has one child, `starter`, a MeshPart at `(5609.75,-3420.76,74.30)`:
Size `0.86 x 0.07 x 0.58`, Color `163,162,165`, Material Plastic, Transparency 0, MeshId
`rbxassetid://135832411190704`, TextureID empty, DoubleSided false. It is a very thin flat plate,
not a pickaxe shape. The Play log also showed `[Pick] Copper Pickaxe: no mesh in
ReplicatedStorage.ToolMeshes.steel, part fallback stands in (shaft 3.30 x 0.18 x 0.18, head 2.20)`:
higher tiers have no mesh template in the place, so they fall back to the plain block shaft and head.
No edit was made to `Pickaxe.luau`.

## Checks

`python -m unittest scripts.test.test_deep_gates` -> 7 tests OK. BETA and map `DeepGates.luau` and
`VillageCavern.luau` copies byte-identical. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected
`Pickaxe.luau` and movement source untouched. No save, no publish.
