# The pickaxe's look and its hit juice (pass 160)

Client-side only. No gameplay number is written from this code: the server still owns hits, Shards and grades.

## Files

| File | Where it goes in the place | What it is |
| --- | --- | --- |
| `src/shared/PickaxeJuice.luau` | `ReplicatedStorage.Shared.PickaxeJuice` (ModuleScript) | the config table, the five tier profiles, the strike window, the hit-point rule |
| `src/client/PickaxeJuiceClient.luau` | `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient` (LocalScript) | every effect: trail, aura, flash, chips, sound, shake, numbers, banner |

## The tier profile table

One row per tier this place has. The glow colours are the five the trail already used in
`MineLifeClient.TOOL_TRAIL`, so nothing shifts under the player.

| `BETA_Pick` | key | name | glow (RGB) | trail width | trail life | aura brightness |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | starter | Starter Pickaxe | 228, 178, 106 | 1.00 | 0.18 s | 0.25 |
| 2 | steel | Steel Pickaxe | 138, 206, 120 | 1.10 | 0.20 s | 0.32 |
| 3 | titanium | Titanium Pickaxe | 78, 224, 230 | 1.20 | 0.22 s | 0.40 |
| 4 | obsidian | Obsidian Pickaxe | 176, 132, 242 | 1.35 | 0.26 s | 0.50 |
| 5 | void | Void-Forged Pickaxe | 255, 255, 255 | 1.50 | 0.30 s | 0.60 |

The guide clip sells a longer ladder, wood up to uranium. This place has five tiers, and every one of them
draws the same imported mesh (`PickaxeTiers.mesh`), so the identity is the glow, the ribbon and the aura, not
the shape. A sixth row is one line in `PickaxeJuice.PROFILES`, one line in `PickaxeJuice.ORDER`, and one row in
`PickaxeTiers.tiers`.

## The strike window

`PickaxeClip` is 33 frames at 30 fps (1.10 s) with contact at frame 12 (0.4000 s). The trail is on for frames 0 to 12, which is
0.0000 s to 0.4000 s, and it is switched off at `0.4000 + trailLife`, so the ribbon fades over the
the strike and the contact and is gone long before the clip ends at 1.1000 s. Outside that window `Trail.Enabled` is false, so
nothing draws while the pickaxe is idle, walking, or down.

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
