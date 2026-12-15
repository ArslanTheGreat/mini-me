# FIRST-MINUTE - five beats in 60 seconds

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

Spec only. The build chat edits `src` and the place. One job per beat, no new UI; the five beats sum to about 60 s.

## 1. The five beats in order

| Beat | What the player does | Game line (12 words max) | Where it points | What it pays | Window |
| --- | --- | --- | --- | --- | --- |
| 1. **Break** | Swing 3 times at `StarterRock` (3 hits, 0.9 s gap) | `Swing the glowing rock three times.` | `StarterRock` at `(4006, 2, 812)`, 6 studs +X from spawn; gold marker, no beam | Rock 5 Shards + step 250 Shards + 20 Glimmer = **255 Shards, 20 Glimmer, 1 loose grade I core** | 0-10 s |
| 2. **Take** | Tap TAKE on the loose core (Q prompt) | `Tap TAKE on the floating core.` | Loose `GemCore` at `(4006, 2.5, 813.2)`; gold marker, no beam | **1 core** in the bag; no Shards; wallet stays 255 Shards, 20 Glimmer | 10-16 s |
| 3. **Cut** | Walk to the town bench and hold CUT 2.0 s on 1 carried core | `Hold CUT at the town bench.` | `Cutting bench` at `(4148, y + 1.4, 764)`; gold marker, no beam | **12 Shards** (tier 1 grade I core, 0 Glimmer); wallet 267 Shards, 20 Glimmer; 0 cores | 16-32 s |
| 4. **Buy** | Tap SHOP, then tap the pickaxe row once | `Buy the Stone Pickaxe in SHOP.` | SHOP HUD button; `Q_Target = nil`; no beam | Costs 250 Shards + 20 Glimmer; Stone Pickaxe in hand, `BETA_Pick = 2`; step +25 Shards -> 42 Shards, 0 Glimmer | 32-44 s |
| 5. **Swing** | Break 1 real seam with the Stone Pickaxe | `Break one real seam with it.` | Nearest real seam (`Guidance.seamSpot`); gold marker + `mine` beam; `THE SEAM` | Seam 5 Shards + step 15 Shards -> **62 Shards**; chain done, Field Work opens | 44-60 s |

The starter core is fixed tier 1, grade I in `PhysicalMining.spawnCore` (not rolled), so the bench cut always pays 12 Shards.

## 2. One line, one job

- Every line asks for one action only: swing, tap, hold, buy, break.
- The bag opens in no beat. Cut may open the cards page once for 2 s (`GirlCardsClient`, `_G.HG_openCards`), then close; no beat needs a screen to finish.

## 3. What already exists (no new UI)

- **Break:** reuse `Guidance` step `first_seam` (`STEPS[1]`, reward 250 + 20), `Guidance.starterSpot`, `Guidance.seamBroke`, `GuidanceHud` panel/marker, `PhysicalMining` `StarterRock` and `MiningService._hit` (5 Shards).
- **Take:** reuse `TakePrompt` (`PhysicalMining.luau:469`, "Take core", Q), `Mining.addCores`, `BETA_Cores`, and `Save.toast`; no existing guide step, so add `take_core` to `STEPS` with the same `Q_*` fields. Starter core keeps only `TakePrompt` (no loose-core cut prompt).
- **Cut:** reuse `Cutting bench` prompt (`CuttingHouse.luau:169`, hold 2.0 s), `CuttingHouse.cut` and its `Cut_Result`/`Cut_ResultAt` result; no existing guide step, so add `cut_core` to `STEPS`; change its local toast to `Save.toast`.
- **Buy:** reuse guide step `buy_pick` (`spot = "shop"`, `where = "THE SHOP"`, reward 25), existing shop entry `pick_up` (`Shop.luau` ITEMS; `Shop.pickOffer(1)` = Stone Pickaxe, 250 Shards + 20 Glimmer) and client row in `HudButtons.luau` `drawShop`; `Guidance.tick` already watches `BETA_Pick >= 2`.
- **Swing:** reuse `five_seams` row fields (`beam = "mine"`, `spot = "seam"`, `where = "THE SEAM"`, reward 15) as `first_real_seam` with goal 1; `Guidance.seamBroke` counts `realBreaks` only while this step is active and `tier ~= "tutorial"`.
- **Notice function:** `Save.toast(player, text)` (`server/Save.luau:312`) sets `BETA_Toast` + `BETA_ToastAt`; `VillageReveal.luau:207` reads it. `Guidance.publish` keeps writing `Q_Title`, `Q_Line`, `Q_Prog`, `Q_Reward`, `Q_Where`, `Q_Target`, `Q_Beam`; add optional `rewardText` so Take shows `+1 core` and Cut `+12 Shards` in the existing reward chip.

## 4. Failure cases

- **Ignores the rock for 20 s:** nudge: `Save.toast(player, "Swing the glowing rock three times.")`, re-point `Q_Target = starterSpot()`, and start the existing idle marker pulse at 20 s on step 1.
- **Breaks the wrong rock:** re-point: no Break progress, no step reward, and no Swing count; toast `"That is not the glowing rock. Follow the gold marker."`; `Q_Target` returns to `StarterRock`; the wrong seam keeps its normal 5 Shards.
- **No shards for the pickaxe:** nudge + re-point: `Shop.buy("pick_up")` refuses with its existing shortfall line; `Guidance` keeps Buy active, toasts `"You need 250 Shards and 20 Glimmer."`, and points `Q_Target` at `seamSpot` (`THE SEAM`, beam `mine`) until the wallet covers 250 Shards + 20 Glimmer; then clear `Q_Target` back to nil (`THE SHOP`).
- **Closes the guide:** nothing: `FIELD GUIDE` stays closed, the quest panel and marker keep the current beat, and it does not reopen or nudge; no beat needs the guide open.

## 5. Proof

- Frame 1 Break: hit 3, panel `BREAK THE GLOWING ROCK`, `1 of 1`, `+250 Shards`; `W_Shards 255`, `W_Glimmer 20`, `BETA_Cores 0`, loose core visible.
- Frame 2 Take: after TAKE, panel `TAKE THE CORE`, `BETA_Cores 1`, `BETA_Toast` shows "Took ... core".
- Frame 3 Cut: after bench hold, panel `CUT THE CORE`, `BETA_Toast` `Cut I: +12 Shards`, `W_Shards 267`, `BETA_Cores 0`.
- Frame 4 Buy: after buy, panel `BUY THE STONE PICKAXE`, Stone Pickaxe in hand, `BETA_Pick 2`, `W_Shards 42`, `W_Glimmer 0`.
- Frame 5 Swing: first real seam break, panel `SWING AT A REAL SEAM`, `1 of 1`, `Q_State done`, `Q_Daily true`, `W_Shards 62`.
- Print `Q_Step` 1..5, the five `Q_Line` texts, times `t1..t5` against `10/16/32/44/60 s`, `W_Shards`, `W_Glimmer`, `BETA_Cores`, `BETA_Pick`, and clean Output.

## 6. No-button check (read-only)

TAKE and CUT are `ProximityPrompt` prompts, not new on-screen buttons: TAKE is `TakePrompt` (`PhysicalMining.luau:469-477`, `ActionText = "Take core"`, `HoldDuration = 0`, parented to the loose `GemCore`); CUT is the `Cutting bench` prompt (`CuttingHouse.luau:169-175`, `ActionText = "Cut core"`, `HoldDuration = 2.0`, parented to `benchPart`). No step asks for a removed button; no beat is `button-to-avoid`.

- **Break: tap-the-thing** - `HG_Swing` binds mouse, touch, F and ButtonX (`MineLifeClient.luau:356-357`); comment says no on-screen SWING button (`:394-397`).
- **Take: prompt** - tap the `TakePrompt` on the core (`PhysicalMining.luau:469-477`); not a new button and no on-screen TAKE button exists.
- **Cut: prompt** - hold the bench `ProximityPrompt` 2.0 s (`CuttingHouse.luau:169-175`); not a new button and no on-screen CUT button exists.
- **Buy: existing button, allowed** - SHOP is the existing HUD button (`HudButtons.luau:813-815`, `HudClient.luau:122`), not SWING, SPRINT, CARDS or BOARD; not `button-to-avoid`.
- **Swing: tap-the-thing** - the same world tap binds the pickaxe swing (`MineLifeClient.luau:356-357, 394-397`); no SWING button.
- **Existing guide rows:** `Guidance.STEPS` (`Guidance.luau:16-68`) and `GuidanceHud.GUIDE_LINES` (`:174-180`) name only existing things (SHOP, BAG, TOOLS, E, Q, cards via bond); none asks for SWING, SPRINT, CARDS or BOARD button. `BagClient.luau:172, 186` keeps CARDS and BOARD in the bag; `PlayerMoves.luau:75-99` keeps sprint on Shift or the stick edge with no button.
