# FIRST 30 SECONDS - the starter rock and the first reward

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Spec only. No game code. Numbers source: repo code today (`Guidance.luau`, `Config.luau`).

## 1. What a new player sees now
- Spawn is `(4000, 0, 812)` (`Guidance.luau:77`); the body stands at `(4000, 3.5, 812)`.
- Step 1 is accepted at join (`Guidance.luau:120`). The panel (`GuidanceHud.luau:61-62`, 566 x 96 at 12, 214) reads `BREAK THE GLOWING ROCK`, `It glows by the spawn. Swing 3 times.`, `0 of 1`, `+250 Shards` (`Guidance.luau:17-27`, `:233`).
- The guide marker points at `workspace.BETA_Nodes.StarterRock`, or at `(4006, 2, 812)` if the model is missing (`Guidance.luau:163-176`). The repo has no builder that makes `StarterRock`; the place cannot be read here, so its presence in v678 is unproven from the repo.
- The first reward comes from `Guidance.seamBroke` -> `advance` -> `award` (`Guidance.luau:288-306`), called when the rock breaks (`PhysicalMining.luau:821`): 250 Shards through `DeepWell.addDust` and 20 Glimmer through `Wallet.add`.
- The repo code and the v646 save note (`SAVE-LOCK.md:28`) say 250 Shards + 20 Glimmer. Use 250 + 20.

## 2. The starter rock
- Place `StarterRock` in `workspace.BETA_Nodes` at pivot `(4006, 2, 812)`: 6 studs +X from spawn, bottom on the deck at y 0, clear of the street and travel doors, outside the mine `nodeArea`. This is the same point as the guide fallback.
- Look: Slate body 4.2 x 4.0 x 3.8 studs (`#686C70`), four small Slate `Shard1..Shard4` wedges, one Neon crystal 1.2 x 2.0 x 1.2 studs on the spawn-facing face in `Config.nodeColors.tutorial` (150, 240, 200), and a `GradeTag` billboard `I` (`MaxDistance` 45). No gold, no purple, no light, no `ProximityPrompt`.
- Attributes: `Kind = "tutorial"`, `SeamTier = "tutorial"`, `Hits = 3`, `Pick = 1`, `Grade = "I"`, `Spent = false`; no `Cavern`. That makes `PhysicalMining.isSeam` accept it (`Grade` is a string) and keeps `Guidance.seamSpot` from picking it.
- It takes 3 hits with the wood pick (pick 1, gap 0.900 s). It pays the existing tutorial values: 5 Shards (`Config.luau:244`) and 1 guaranteed core (`Config.nodes.tutorial.guaranteedCore = true`, `Config.luau:24`), forced to grade I by `Grade = "I"`. No new currency.

## 3. The first reward
- On hit 3 the break pays 5 Shards + 1 grade I loose core; the same hit runs step 1 and adds 250 Shards + 20 Glimmer. Total: **255 Shards, 20 Glimmer, 1 grade I core**. Cutting the core later pays 12-220 Shards by tier (32.82 average, `Config.economy.shardPerCut`).
- Moment: hit 3 lands at about 3-5 s from join (6 studs walk = 0.33 s at 18; three swings at 0.900 s plus the 0.4 s impact marker). Target: under 10 s.
- Shown by existing files, no new HUD: `WalletHud.luau` reveals the `Shards 255` and `Glimmer 20` chips and pops Shards (`MineLifeClient.luau:291` calls `_G.HG_WalletPop` on the break); `GuidanceHud.luau` redraws step 2 (`BUY THE STONE PICKAXE`, 0 of 1, +25 Shards); `VillageReveal.luau` shows the core card (`Tier N core`, `Grade I of 5`) when `BETA_Toast` carries `core`; `PhysicalMining.breakSound` plays the break sound (`rbxassetid://6895079853`). The card reads the one core that popped, not a second core.

## 4. The one wrong thing to avoid
Nothing that needs the bag open, no tutorial text wall, no menu. The panel is already on screen; the reward lands in the wallet on the break, the card closes itself, and the player can run the whole time.

## 5. Proof
- One 720 x 1280 frame at spawn before the first swing: `StarterRock` in view with the gold guide marker, and the panel showing `BREAK THE GLOWING ROCK`, `It glows by the spawn. Swing 3 times.`, `0 of 1`, `+250 Shards`.
- After three swings print and check: `hit=3/3`, `tier=tutorial`, `core=1 GradeName=I`, `W_Shards 0 -> 255`, `W_Glimmer 0 -> 20`, `Q_Step 1 -> 2`, `join_to_break_s < 10`. One frame right after the break shows the core card and both wallet chips.
