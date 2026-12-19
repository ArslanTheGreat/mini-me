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
| 2 | `stone` | Stone Pickaxe | 250 | 20 | 1.03 | 168, 176, 168 | starter mesh |
| 3 | `copper` | Copper Pickaxe | 650 | 45 | 1.07 | 214, 132, 74 | steel mesh |
| 4 | `iron` | Iron Pickaxe | 1600 | 100 | 1.11 | 138, 206, 120 | steel mesh |
| 5 | `gold` | Gold Pickaxe | 3800 | 220 | 1.15 | 246, 206, 96 | titanium mesh |
| 6 | `crystal` | Crystal Pickaxe | 9000 | 500 | 1.19 | 78, 224, 230 | titanium mesh |
| 7 | `obsidian` | Obsidian Pickaxe | 21000 | 1200 | 1.24 | 176, 132, 242 | obsidian mesh |
| 8 | `uranium` | Uranium Pickaxe | 48000 | 3000 | 1.28 | 255, 255, 255 | void mesh |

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

## Templates in hand (pass 170)

`PickaxeLadder` is still the one truth. Each rung's `borrow` names the template folder entry it clones:
wood and stone `starter`, copper and iron `steel`, gold and crystal `titanium`, obsidian `obsidian`, uranium
`void`. `PickaxeLadder.OWNED_MESHES` holds the five asset ids and `PickaxeLadder.OWNED_META` holds each mesh's
triangles and GLB path from `projects/hidden-gems/assets/ASSET-IDS.md`.

`PickaxeTiers.tiers[i].template` now reads `row.borrow`, and its `mesh`, `meshPart`, `tris` and `glb` come from
that borrowed mesh. `Pickaxe.build` clones `ReplicatedStorage.ToolMeshes.<template>` and stamps `MeshTemplate`
and `HandleKind` on the tool, and prints `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.<template>`.
`ToolOwn.sync` and `ToolOwn.equip` rebuild a pickaxe whose tier, name, template or handle kind is stale, so a
buy or a `BETA_Pick` change puts the new borrowed pick into the hand. No new asset was uploaded.

## Studio work still owed by the owner

1. Place the five already-owned Blender pick meshes as `MeshPart`s under `ReplicatedStorage.ToolMeshes` with the
exact names `.starter`, `.steel`, `.titanium`, `.obsidian` and `.void`, using the ids in
`projects/hidden-gems/assets/ASSET-IDS.md` / `PickaxeLadder.OWNED_MESHES`:
`86947868246397` (starter), `140627048036560` (steel), `90872020148274` (titanium), `118844165238489` (obsidian)
and `112812882707286` (void). The current `ToolMeshes.starter` is still the imported CC0 mesh, so it must be
replaced by the Blender starter MeshPart; the other four do not exist yet. Until they are placed, a missing
template falls back to the two-part handle and prints the missing-template line.
2. Run one real Play proof: buy or grant tier 2 (Stone Pickaxe) and a later borrowed rung (for example Copper at
tier 3), and confirm the new blade is visible in the hand with
`[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.<borrow>` in the console, captured as five frames
under `docs/PLAY-PROOF-PROTOCOL.md`.

Nothing was run in the engine for pass 170. A player on pick 6 through 8 sees the Crystal, Obsidian and Uranium
names; the saved `profile.pick` values 1 to 5 still work, and level 6 to 8 is new.
