# The pickaxe ladder (pass 165)

Data only. No code change to the swing or the juice, no upload, no new asset.

**The one file that owns the truth: `src/shared/PickaxeLadder.luau`.** The tier list, the juice profiles and the
market price all read it.

## What we had before (read from the four files)

| # | key | name | price | owned mesh id | glow | extra swing speed |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `starter` | Starter Pickaxe | 0 Shards, 0 Glimmer | `86947868246397` | 228, 178, 106 | none, 1.00 |
| 2 | `steel` | Steel Pickaxe | 250, 20 | `140627048036560` | 138, 206, 120 | none, 1.00 |
| 3 | `titanium` | Titanium Pickaxe | 900, 60 | `90872020148274` | 78, 224, 230 | none, 1.00 |
| 4 | `obsidian` | Obsidian Pickaxe | 2400, 160 | `118844165238489` | 176, 132, 242 | none, 1.00 |
| 5 | `void` | Void-Forged Pickaxe | 6000, 400 | `112812882707286` | 255, 255, 255 | none, 1.00 |

Three things were true of all five:

- **No tier was faster.** `PickaxeTiers.HIT_INTERVAL = 0.4` and `Config.economy.toolSwingGap` is `0.4` five times.
  The tier only changed the name, the reach and the trail colour.
- **None of the five meshes was drawn.** Pass 142 moved every tier to the imported CC0 mesh (`90558398660798`, the
  MeshPart `135832411190704`), because a script cannot write a MeshPart's id. The five Blender ids stayed on record in
  `ASSET-IDS.md`, unused.
- **The five names came from another game** and did not match the clip. That is what this pass fixes.

## The ladder now

| # | key | name | price (Shards) | Glimmer | speed | glow | borrows |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `wood` | Wood Pickaxe | 0 | 0 | 1.00 | 228, 178, 106 | starter mesh |
| 2 | `stone` | Stone Pickaxe | 250 | 20 | 1.05 | 168, 176, 168 | starter mesh |
| 3 | `copper` | Copper Pickaxe | 650 | 45 | 1.07 | 214, 132, 74 | steel mesh |
| 4 | `iron` | Iron Pickaxe | 1600 | 100 | 1.15 | 138, 206, 120 | steel mesh |
| 5 | `gold` | Gold Pickaxe | 3800 | 220 | 1.21 | 246, 206, 96 | titanium mesh |
| 6 | `crystal` | Crystal Pickaxe | 9000 | 480 | 1.27 | 78, 224, 230 | titanium mesh |
| 7 | `obsidian` | Obsidian Pickaxe | 21000 | 1000 | 1.34 | 176, 132, 242 | obsidian mesh |
| 8 | `uranium` | Uranium Pickaxe | 48000 | 2100 | 1.42 | 255, 255, 255 | void mesh |

**Why the price curve is shaped this way:** wood is free and every rung after it is about 2.3 to 2.7 times the one
before, so each pick is a session's work and never a wall, and Glimmer climbs faster than Shards because it comes only
from cut seam cores - which keeps the top of the ladder tied to the loop the owner wants run.

**Why the speed curve is shaped this way:** pass 167 split what the multiplier was doing. **The clip is fixed at
0.667 s (20 frames at 30 fps, the owner's spec) on every rung** - a better pick must not make the animation shorter,
or it goes floaty with a new coat of paint. The multiplier shortens the **gap between swings** instead, 0.900 s at
wood to 0.703 s at uranium, so a better pick swings **sooner**, not faster, and the gap never drops under 0.70 s,
which is past the clip's own 0.667 s, so two swings never overlap.

## What replaced what in the juice profiles

`PickaxeJuice.PROFILES` used to be five hard-coded rows. It is now built from the ladder, one row per rung, and
`PickaxeJuice.ORDER` is `PickaxeLadder.order()`. The glow comes straight from the ladder row, so a colour is written
once. The trail numbers climb across the eight from the first rung to the last, and land on the numbers the old `void`
row carried at the top:

| field | first rung | last rung | was |
| --- | --- | --- | --- |
| `trailWidth` | 1.00 | 1.50 | 1.00 starter to 1.50 void |
| `trailLife` | 0.18 s | 0.30 s | 0.18 to 0.30 |
| `aura` | 0.25 | 0.60 | 0.25 to 0.60 |

`PickaxeTiers.tiers` is also built from the ladder now: eight rows, each carrying the ladder's `price`, `glimmer`,
`speed`, `glow`, and the `borrow` mesh plus its id. `Config.economy.pickPrice` is `PickaxeLadder.prices()`, so the
market cannot sell a price the ladder does not hold.

## The one file the studio chat must not edit for a tier number

**`src/shared/PickaxeLadder.luau`.** Change a name, a price, a speed or a glow there, once. Do not edit
`PickaxeJuice.PROFILES`, `PickaxeJuice.ORDER`, `PickaxeTiers.tiers` or `Config.economy.pickPrice` for a tier - they
are built from the ladder at load, and an edit there is lost or worse, a second copy that drifts.

## Tests

`scripts/test/test_pickaxe_ladder.py` - 7 tests, offline: eight rows in order, the price rising on a 2 to 3 times
curve, the speed rising and capped so the clip never blurs, every borrow inside the five meshes we own and every mesh
used, every glow inside 0..255, and the drift test that the juice, the tiers and the price all read the ladder with no
copy of their own left behind.

## Not done

Nothing was run in the engine, and no mesh was uploaded. Every placed pick still draws the imported CC0 mesh; the
`borrow` field only records which owned mesh a rung means until the owner sends the real models. A player on pick 6
through 8 now sees the Crystal, Obsidian and Uranium names; the saved `profile.pick` values 1 to 5 still work, and
level 6 to 8 is new.
