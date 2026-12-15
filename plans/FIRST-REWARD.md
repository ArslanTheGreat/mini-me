# FIRST REWARD - 250 Shards + 20 Glimmer, Stone Pickaxe in hand

Spec for job 2 of `plans/NEXT-THREE.md`. No game code here; the build chat edits `src` and the place.

## 1. What the player feels

- **The number is not 50.** The pickaxe ladder (`PickaxeLadder.luau:65-66`) makes wood free and Stone Pickaxe **250 Shards + 20 Glimmer**. 50 is the stale hardcoded Shop price (`Shop.luau:21`) and the Deep Well pull cost (`Config.luau:183`). The ladder is the truth; do not change it.
- Within **90 s of the first rock**: break the rock (3 hits, 30 s limit from FIRST-30-SECONDS) -> get 1 grade I core -> step 1 pays **250 Shards + 20 Glimmer** (this supersedes the 10 Shards in `plans/FIRST-30-SECONDS.md`; job 2 says tune the starter reward).
- Step 2 appears: title `BUY THE STONE PICKAXE`; line `Tap SHOP. Buy the Stone Pickaxe.`; progress `0 of 1`; reward `+25 Shards`; where `THE SHOP`.
- Tap the existing SHOP button (`HudButtons.luau:353-355`), tap the Stone Pickaxe row: `W_Shards 250 -> 0`, `W_Glimmer 20 -> 0`, `BETA_Pick 1 -> 2`. The Stone Pickaxe is in the hand, glow grey instead of gold, step 2 ticks.
- **Blade truth:** all tiers draw the same CC0 mesh (`PickaxeTiers.luau:55`, `PickaxeLadder.luau:18-20`); wood and stone both borrow `starter` (`PickaxeLadder.luau:65-66`). The visible change is the glow/aura/trail colour and the name `Stone Pickaxe`. A new blade shape needs a placed `ReplicatedStorage.ToolMeshes` template and waits.

## 2. What exists now

- **Cheapest tier:** `PickaxeLadder.luau:66` Stone Pickaxe `price = 250, glimmer = 20, speed = 1.03, gap = 0.874, glow = {168,176,168}, borrow = "starter"`; wood is line 65 (0, 0, gap 0.900, glow 228,178,106); `MAX_TIER = 8` line 60. It drops nothing: it sets `BETA_Pick` 2, tool name `Stone Pickaxe`, gap 0.900 -> 0.874 s; `PickaxeJuice.luau:76-87` gives glow 168,176,168, trail width 1.00 -> 1.07, trail life 0.18 -> 0.20 s, aura 0.25 -> 0.30.
- **Shop:** `Shop.luau:16-31` hardcodes `pick_up` "Pickaxe tier up" at **50 Shards** (line 21) and describes a five-tier ladder (line 20); `Shop.state` `canBuy` checks shards only (line 68); `Shop.buy` spends (line 93), caps `profile.pick` at **5** (line 99), sets `BETA_Pick` (line 100), saves; remotes at 132-144. No Glimmer charge and no 8-tier cap.
- **Wallet:** `Wallet.luau:13` publishes `W_Shards`, `W_Glimmer`, `W_Lumen`; add 37-45; spend 47-55; push 58-67. `WalletHud.luau:10-14, 95` and `HudClient.luau:96-97` already show a Glimmer chip when it is above 0. Existing SHOP panel `HudButtons.luau:206-253` shows `Shards: N` (230), `Pickaxe tier: N of 5` (233, stale total), item row `name - price shards` with note (236-248), dims the row by `canBuy` (247), and redraws after a buy (239-247).
- **Drops today:** seam break pays 5 Shards (`Config.luau:175`); cutting a loose tier 1 grade I core pays 12 Shards (`Config.luau:200-201`, `CuttingHouse.luau:37-51`); Glimmer is 3 only when `core.fromKind == "seam"` (`CuttingHouse.luau:48-49`, `Config.luau:208`). `PhysicalMining.luau:359, 392` maps only `dark` to `seam`; tutorial/timber cores cut for **0 Glimmer**. The starter rock gives 0 Shards + 1 grade I core (0 Shards, 12 Shards on cut).
- **Where the first 50 points today:** `Guidance.luau:47-56` step `fifty_Shards` "EARN 50 SHARDS", line "Every seam pays Shards. The Deep Well asks 50.", beam `well`, where `THE DEEP WELL`, spot `well`; `spotFor` (`161-168`) sends to `WELL_SPOT` (`78`). Step 5 `first_girl` (`57-66`) also pulls at the Deep Well, costing 50 (`Config.luau:183`, `DeepWell.luau:18`, spent at 218-228). No step points at the Pickaxe.

## 3. The smallest change that ships

- **Shop price and gate (`Shop.luau`):** build the pickaxe row from the next ladder rung, not a constant. For `pick = 1`: name `Stone Pickaxe` (`row.name`), price 250 (`row.price`), glimmer 20 (`row.glimmer`), note `Needs 20 Glimmer. Blade changes in hand.`; `canBuy = pick < PickaxeLadder.MAX_TIER and shards >= 250 and glimmer >= 20` (line 68). In `Shop.buy`: refuse at pick 8; check both balances; `Wallet.spend` 250 Shards and 20 Glimmer (refund Shards if Glimmer fails); set `profile.pick = pick + 1` up to `MAX_TIER` 8 (replace `math.min(5, ...)` line 99); set `BETA_Pick`; save; state line `bought Stone Pickaxe`, `pickAfter = 2`.
- **Pickaxe hand (`Shop.luau` + `ToolOwn.luau`):** after setting `BETA_Pick`, call `ToolOwn.sync(player)` then `ToolOwn.equip(player, "pickaxe")`. `ToolOwn` already listens to `BETA_Pick` (`348-350`), retires the old pick and puts the fresh tier tool in the Backpack (`221-246`), but does **not** equip it; without `equip` the hand is empty until the TOOLS row. `ToolOwn.equip` (`284-308`) puts `Stone Pickaxe` in the hand; `PickaxeClient.luau:207-209` refreshes; `PickaxeJuiceClient.luau:466-480` binds the new tool and applies the stone profile (glow 168,176,168, aura 0.30, trail 1.07).
- **Guidance (`Guidance.luau`):** `STEPS[1]` (`17-26`) keeps the FIRST-30 words/target and changes `reward = 250`; add `glimmer = 20`. In `award` (`269-281`) pay Glimmer through `Wallet.add(player, "glimmer", step.glimmer, "guide step 1")` when present; the existing Glimmer wallet chip shows it, no HUD edit. Replace `fifty_Shards` (`47-56`) with `buy_pick` and move it to step 2: title/line above, goal 1, reward 25, beam `""`, where `THE SHOP`, `spot = "shop"`; `tick` sets `s.bought = true` when `BETA_Pick >= 2`; `haveOf` (`171-182`) returns `math.min(s.bought and 1 or 0, 1)` for `buy_pick`; `publish` (`208-236`) leaves `Q_Target` nil for `spot == "shop"` so the world marker hides (`GuidanceHud.luau:375-379`). Move `five_seams` (`27-36`) to step 3; keep `dark_tier` and `first_girl` as steps 4-5.
- **Feedback:** existing HUD redraw shows Shards drop 250 and `Pickaxe tier: 2 of 5`; the new grey-glow Stone Pickaxe is in hand; console prints `[Shop] ... bought Stone Pickaxe for 250 shards`, `[Wallet] spend shards -250 -> 0`, `[Wallet] spend glimmer -20 -> 0`, `[Pick] tier 2 in hand: Stone Pickaxe`. No rejection text in the panel; the dim row is the gate, server refuses.
- **One line the player reads:** `Needs 20 Glimmer. Blade changes in hand.` (server item note; 40 chars, fits the 244 px note label at `HudButtons.luau:138-148`).
- **Waits for Boofy (HUD owner):** the tier label `N of 5` -> `N of 8` (`HudButtons.luau:233`), a Glimmer cost in the row title (`name - price shards` only, line 237), and a visible "bought" line; until then the item note and server prints carry it. No new HUD in this job.

## 4. Guards

- Locked movement: no edit to `MovePose`, `MovePoseRunner`, `Locomotion`; leave `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id, speeds 18/26 and camera.
- Cards and chibis: no edit to `GirlCards`, `DeepWell` pulls, `CardArt.luau`, `CardArtIds`, chibis. The Deep Well pull cost 50 stays, but no opening step points there now.
- Mine: parked; no seam geometry, riser, rock skirt, cave light, `LightZone_*` or deep-hall edits.
- Seam finder: `Guidance.seamSpot` (`138-159`), `PhysicalMining.seamFolders` (`595-607`), `isSeam` (`609-615`) untouched; the starter rock still has no `Cavern`.
- HUD and look: no edit to `GuidanceHud`, `WalletHud`, `HudButtons`, `HudLayout`, `HudClient`, `BagClient`; no new colour, light or mesh; no gold or purple.

## 5. Proof

One portrait phone frame under 90 s after the first rock, brand-new account: Stone Pickaxe in hand with grey glow/aura, SHOP panel open showing `Shards: 0` and `Pickaxe tier: 2 of 5` (the 25-Shard step 2 reward lands on the next tick; reopen shows 25). Print and check: Shards before **250**; cost **250 Shards + 20 Glimmer**; tier before **1 (wood)**, after **2 (stone)**; `W_Shards 250 -> 0`; `W_Glimmer 20 -> 0`; `BETA_Pick = 2`; `[Pick] tier 2 in hand: Stone Pickaxe`; `[Juice] ... glow 168,176,168`; seconds from first rock to in hand < 90 s. The silhouette is the same CC0 mesh; the frame shows the grey glow/aura change and the tool name.
