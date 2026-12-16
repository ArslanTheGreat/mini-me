# The pickaxe's look and its hit juice (pass 160)

Client-side only. No gameplay number is written from this code: the server still owns hits, Shards and grades.

## Files

| File | Where it goes in the place | What it is |
| --- | --- | --- |
| `src/shared/PickaxeJuice.luau` | `ReplicatedStorage.Shared.PickaxeJuice` (ModuleScript) | the config table, one profile per ladder rung, the strike window, the hit-point rule |
| `src/client/PickaxeJuiceClient.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient` (LocalScript) | every effect: trail, aura, flash, chips, sound, shake, numbers, banner |

## The tier profile table

The table is **built from `PickaxeLadder.rows`**, one row per rung, so a glow colour or a name is written once
in the place. The trail numbers climb from the first rung to the last: width 1.00 to 1.50, life 0.18 to 0.30 s,
aura 0.25 to 0.60. A new rung in the ladder gets a profile with no change here.

| `BETA_Pick` | key | name | glow (RGB) | trail width | trail life | aura brightness |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | wood | Wood Pickaxe | 228, 178, 106 | 1.00 | 0.18 s | 0.25 |
| 2 | stone | Stone Pickaxe | 168, 176, 168 | 1.07 | 0.20 s | 0.30 |
| 3 | copper | Copper Pickaxe | 214, 132, 74 | 1.14 | 0.21 s | 0.35 |
| 4 | iron | Iron Pickaxe | 138, 206, 120 | 1.21 | 0.23 s | 0.40 |
| 5 | gold | Gold Pickaxe | 246, 206, 96 | 1.29 | 0.25 s | 0.45 |
| 6 | crystal | Crystal Pickaxe | 78, 224, 230 | 1.36 | 0.26 s | 0.50 |
| 7 | obsidian | Obsidian Pickaxe | 176, 132, 242 | 1.43 | 0.28 s | 0.55 |
| 8 | uranium | Uranium Pickaxe | 255, 255, 255 | 1.50 | 0.30 s | 0.60 |

Every rung draws its borrowed template (`ReplicatedStorage.ToolMeshes.<row.borrow>`), so the identity is the blade, the glow, the ribbon and the
aura, not the shape.

## The strike window

`PickaxeClip` is 20 frames at 30 fps (0.667 s), contact on frame 7 (0.2333 s), follow-through from frame 12
(0.4000 s) - the owner's spec. The trail is on from frame 0 to the clip's last follow-through frame, read in
`PickaxeJuice.windowFrames()`, and it is switched off at `0.4000 + trailLife`, so the ribbon fades across the
strike and the contact and is gone before the clip ends at 0.667 s. Outside that window `Trail.Enabled` is false,
so nothing draws while the pickaxe is idle, walking, or down.

**No time here is a hard-coded second.** The clip was retimed once and put back, and every time in this pass reads
the clip: the window from `FOLLOW_FRAME`, the shot delays in `tools/juice_shots.py` from `CONTACT_TIME` and
`LENGTH`. A moved clip moves them with it.

## The switch

`PickaxeJuice.CONFIG.enabled = false` stops the whole pass. Each effect also has its own flag: `trail`, `aura`,
`flash`, `chips`, `sound`, `shake`, `numbers`, `banner`.

## What the studio chat must add to the place

1. `ReplicatedStorage.Shared.PickaxeJuice` — a **ModuleScript**, source from `src/shared/PickaxeJuice.luau`.
2. `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient` — a **LocalScript**, source from
   `src/client/PickaxeJuiceClient.luau`.
3. Nothing else. No part, no attachment, no mesh, no decal, no texture, no new asset id. The two trail
   attachments and the aura light are made on the Handle at equip and destroyed at unequip.
4. Already true in the place, and needed: the pickaxe Tool has a `Handle` that is a BasePart; `MineLifeRemotes`
   has `Impact` and `CorePop`; the seams sit in `BETA_Nodes` or an `HG_Ore_*` folder; a core carries `Grade`
   and `GradeName`.
5. If `PickaxeSwing.play` is renamed or its arguments change, tell me: the juice wraps that function and calls
   through, so a rename is one line here.

## What it reads, never writes

- `Impact` (the hit event the server already sends): the contact point, the tier, the trail colour, and whether
  the blow broke the seam.
- `CorePop` (the drop event the server already sends): the point the core popped from. The banner reads the
  `Grade` the core already carries. There is no second roll.
- The seam's own `MineStr` attribute, to show 1 or 2 hit points. The rule is the server's: one hit, plus one
  more when the pick is tier 2 or better and the third hit lands.
