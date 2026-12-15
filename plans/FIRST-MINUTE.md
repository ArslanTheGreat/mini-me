# FIRST-MINUTE - the first 60 seconds, five beats

Master's order: the first-minute tutorial is last on the list. This is a spec only; the build chat edits `src` and the place.

## 1. What a player sees now

- Spawn is `(4000, 0, 812)` (`Guidance.luau:76`). Step 1 is accepted at join (`:119`), so the panel shows at once. It draws `Q_Title`, `Q_Line`, `Q_Prog` and `Q_Reward` (`Guidance.luau:215-221`) in the panel at left 12, 214, size 566 x 96 (`GuidanceHud.luau:59-62, 334-343`).
- Current step 1 says `BREAK YOUR FIRST SEAM` / `A seam glows close to the spawn. Walk up and swing.` (`Guidance.luau:19-20`; HUD defaults `GuidanceHud.luau:69-71`). The gold marker (`GuidanceHud.luau:358-370`) points at the nearest mine seam via `Guidance.luau:138-168`, with the `mine` beam (`:23`); with no seam it falls back to `SPAWN + (0, 0, 4)` (`:158`).
- The `FIELD GUIDE` button sits at 12, 320 and its panel starts closed (`GuidanceHud.luau:139-156`). Its five lines (`:174-179`) mention the bench and tools. Field work stays hidden until the chain ends (`:346-347`). The idle pulse fires after 30 s (`:394`).
- **Where a player gets lost now:** the marker sends a new player into the parked mine, not to a rock on the spawn deck. The repo has no starter rock and no shop step. Step 4 is `EARN 50 SHARDS` (`Guidance.luau:47-56`) and points at `WELL_SPOT`, so 50 Shards leads to a Deep Well pull, not the Stone Pickaxe. The starter rock and the shop step exist only in the `FIRST-30-SECONDS` and `FIRST-REWARD` specs.

## 2. The five beats

| beat | title (<= 6 words) | line (<= 6 words) | exact trigger | reward / place |
| --- | --- | --- | --- | --- |
| 1. Break the glowing rock | `BREAK THE GLOWING ROCK` | `It glows by the spawn.` | `StarterRock` takes 3 hits (`Hits = 3`); it breaks on hit 3. | `+50 Shards`, `+20 Glimmer`; `Q_Step` 2; `THE GLOWING ROCK` |
| 2. Take the core and see the Shards | `TAKE THE CORE` | `See your Shards go up.` | Tap the core prompt; the core enters the bag and the wallet shows 50 Shards. | `Shards shown`; `Q_Step` 3; `THE CORE` |
| 3. Cut or sell it at the bench | `CUT THE CORE` | `Use the bench in town.` | Cut one carried grade I core at the town-centre bench. | `Core cut`; `Q_Step` 4; `THE BENCH` |
| 4. Buy the Stone Pickaxe | `BUY THE STONE PICKAXE` | `Costs 250 Shards, 20 Glimmer.` | Tap SHOP, tap Stone Pickaxe; spend 250 Shards and 20 Glimmer. | `+25 Shards`; `Q_Step` 5; `BETA_Pick` 1 -> 2; tool in hand; `THE SHOP` |
| 5. Swing at a real seam | `SWING AT A REAL SEAM` | `Break one seam with it.` | Break one real seam while `BETA_Pick` is 2 or more. | `Seam broken`; chain ends; `Q_Daily` true; `THE SEAM` |

- All titles, lines, rewards and places are 6 words or less.
- `GuidanceHud` already draws title, line, progress, reward and marker. No new panel or button. The marker hides for the Shop beat: `Q_Target` nil when `spot == "shop"` (`FIRST-REWARD`).

## 3. The rules

- No new HUD beyond what `GuidanceHud` already draws. No edit to `HudLayout`, `HudButtons`, `WalletHud`, `HudClient` or `BagClient`; Boofy owns them.
- No blocking panels and no modal pop-ups. The player can run at all times; every beat is feedback on the same panel and marker.
- No change to movement, the wind, the crater or the pickaxe. Walk 18, sprint 26, the locked turn and the burst stay as v666.
- No new `ScreenGui`, no fade, no cutscene, no input lock, no new sound or asset.
- One step at a time; no skip and no stacking. `Q_Prog` is always `0 of 1` or `1 of 1`.

## 4. What is skipped and why

- **Cards:** parked until Master sends new images, and a Deep Well pull is not the first-minute reward.
- **Daily:** resets in 15/20/30 minutes (`Guidance.luau:70-74`) and must not compete with the first rock.
- **Ultimates:** not wired (`Ultimate.luau` says "Not wired yet") and too far from the first swing.
- **Mine:** parked by Master; the first rock sits on the spawn deck, outside the mine.

## 5. Proof

- Fresh Play, new account, portrait phone. Run the five beats in order and print the time each took from join: beat 1 < 30 s, beat 2 < 40 s, beat 3 < 60 s, beat 4 < 120 s, beat 5 < 150 s.
- One frame per beat at the moment the beat completes: 1 rock breaks, 2 Shards show, 3 bench cut, 4 Stone Pickaxe in hand at SHOP, 5 first seam break.
- Print `Q_Step`, `Q_Title`, `Q_Prog`, `W_Shards`, `W_Glimmer`, `BETA_Pick` and the five times.
- Check no panel blocks running: hold W through all five beats and read the frame times.
