# ECONOMY FINDING - every break drops a core, not one in three
**Guard:** `scripts/test/test_core_chance.py` (`test_the_real_tree_reads_core_chance_and_guaranteed_core`) exists and is red until the core drop path reads `coreChance` and honours `guaranteedCore`.

Plain page for Master and the build chat. No game code here.

## 1. What the code does now

- `PhysicalMining.luau:554-579` `popCore` always makes a core. Line 572 has no chance roll:
  `local core = spawnCore(pivot * CFrame.new(0, 0.5, 1.2), player, tier, forced)`
- The break block calls `popCore` on every break at `PhysicalMining.luau:824` (`popCore(seam, player, tier)`).
- `Config.luau:18` has `Config.coreChance = 1 / 3`, but no file reads it. `Mining.luau:35-37` `Mining.coreRoll` uses it, and no caller uses `Mining.coreRoll`.
- `Config.luau:22` has `tutorial = { hits = 3, regrow = 5, guaranteedCore = true, pick = 1 }`, but no file reads `guaranteedCore`. Every seam, tutorial included, drops a core today.
- Tier and grade come from `Mining.makeCore` with `tierWeights = {50,27,14,7,2}` and `gradeWeights = {40,30,18,9,3}` (`Config.luau:13-14`). A node's `Grade` attribute forces the grade (`PhysicalMining.luau:559-572`).

## 2. What that means

- A seam break pays **5 Shards** (`Config.luau:175`). One random core cut pays **54.83 Shards** on average: tier and grade weights over `shardPerCut` (`Config.luau:200-205`). Dark seam cores also add 3 Glimmer each (`Config.luau:208`); other cores add 0.
- **Now (core every break): 5 + 54.83 = 59.83 Shards a seam.**
- **With the 1/3 chance read: 5 + 54.83 / 3 = 23.28 Shards a seam.**
- Stone Pickaxe costs **250 Shards + 20 Glimmer** (`PickaxeLadder.luau:66`). 20 Glimmer needs 7 seam cores at 3 each.
  - Now: 4.18 seams for the Shards, 7 seams for the Glimmer: **7 seams** (418.8 Shards, 21 Glimmer on average).
  - With 1/3: 10.74 seams for the Shards, 21 seams for 7 Glimmer cores: **21 seams** (488.8 Shards, 21 Glimmer on average).

## 3. The two fixes

- **Fix A - read the chance and the guarantee.** In `popCore` (`PhysicalMining.luau:554`), before line 572, read `local kind = seam:GetAttribute("Kind")` and `local def = kind and Config.nodes[kind] or nil`; add `if not (def and def.guaranteedCore) and math.random() >= Config.coreChance then return end` (no core, no `CorePop` event, no print). Keep `Config.coreChance = 1 / 3` and `guaranteedCore = true`. After: **23.28 Shards a seam**; a normal seam drops **1 core in 3**; the tutorial rock still drops **1 core every break**; Stone Pickaxe takes **21 seams** average.
- **Fix B - delete the dead keys.** If Master prefers cores on every break, delete `Config.coreChance = 1 / 3` (`Config.luau:18`), delete `guaranteedCore = true` (`Config.luau:22`), and delete the unused `Mining.coreRoll` (`Mining.luau:35-37`). After: numbers stay as now, **59.83 Shards a seam**, **30 cores per 30 breaks**, Stone Pickaxe **7 seams**.
- **Pick: Fix A.** Master said "do what u think" on 2026-12-15. The drop contract says a core in 1 seam in 3 (`docs/MODULE-CONTRACT.md:125-127`), and the 1/3 chance makes the Stone Pickaxe a real reward at 21 seams, not a 7-seam giveaway; the guaranteed tutorial core protects the first rock.

## 4. What it does not touch

- Seam pay **5 Shards** (`Config.luau:175-177`).
- Ladder prices (`PickaxeLadder.luau:65-72` and `Config.luau:213`).
- Grade tiers and weights (`Config.luau:13-15`, `200-208`).
- The look: no colours, materials, lighting or meshes.
- The HUD: no client or UI file.
- Also no change to Glimmer, the 2 s cut time, cards, chibis, movement or the mine.

## 5. The proof

- **Now, 30 normal seam breaks:** print `cores=30`, `base=150`, `core cut ~1,644.8`, `total ~1,794.8 Shards` (average; plus 90 Glimmer if all dark seam cores).
- **Fix A, 30 normal seam breaks:** print actual `cores` (expect **10**) and `total` (expect **698.3 Shards**: 150 base + 548.3 core cut). Also break the tutorial rock once: print `cores=1`, `grade=I`.
- A new player now gets a core on every break and the Stone Pickaxe in about 7 seams; with Fix A a core is a find, the pick takes about 21 seams, and the first step pays 250 Shards + 20 Glimmer while the rock gives 5 Shards and one core.
