# Card Audit Pass 69 — old save conversion, visible EXP text, legacy aliases and lumen drift guard

Base: `c30cc3a53` (Card Audit Pass 68). TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish.
Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. The 29 non-mine card audit is intact. Save.luau, Boofy HUD files, Gemkin data, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, movement and mine are untouched. BETA and map copies are byte-identical. Outside-lane Save.hydrate non-table cards, HG_TalkOpen no writer and HUD toast 16 against server 14 (server 14 is right) remain reported only.

## Target 1 — old save glimmer converts once, exp save untouched

Target 1 already correct. Check run: static source checks plus model tests of `Save.hydrate` and `Wallet.ensure` on old and new saves. No Save or Wallet edit was made; Save.luau is outside lane and read only.

- `projects/hidden-gems-beta/src/server/Save.luau:88` — blank wallet is `{ shards = 0, exp = 0, lumen = 0 }`.
- `Save.luau:117-123` — when `p.wallet.exp == nil`, old `p.wallet.glimmer` becomes `p.wallet.exp = math.floor(old)` once.
- `Save.luau:124-126` — old top-level `p.glimmer` sets `p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))`, so a mirrored old balance converts to the same value, not a double count.
- `Save.luau:127-128` — `Logic.normalise(p.wallet)` drops the old key; `p.exp` mirrors the final wallet exp.
- `projects/hidden-gems-beta/src/server/Wallet.luau:28-40` — `Wallet.ensure` performs the same one-time move from `p.glimmer` or `p.wallet.glimmer` into exp and normalises.

Checks run:
- Old save `{ shards = 4, wallet.glimmer = 7 }` loads as `{ shards = 4, exp = 7, lumen = 0 }`.
- Old save holding both `wallet.glimmer = 7` and top-level `glimmer = 7` loads as exp 7, not 14; with wallet 5 and top-level 20 it loads as exp 20 (max, not sum).
- Loading the same old save twice gives exp 7 both times; loading the already-hydrated profile again also keeps exp 7.
- A save already on exp `{ shards = 9, exp = 11, lumen = 4 }` stays `{ 9, 11, 4 }`; a stale smaller top-level glimmer 5 also leaves exp 11 untouched.
- Old save shards and lumen are preserved while glimmer becomes exp.

## Target 2 — what the player sees

Target 2 already correct. Check run: scanned all 2792 quoted string literals across the 7 lane source files and every visible `.Text` assignment in `GirlCardsClient.luau` and `CardArt.luau`; zero strings contain Glimmer or `W_Glimmer`.

- Every string checked: 2792 literals in `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` and `Roster.luau`. No card text says Glimmer anywhere on the page, the detail line or the award message.
- Pass 70 update: `GirlCompanions.luau` gained 17 guard strings for travel, ride and NPC prompt avoidance; the current lane string count is 2809 (2792 at the pass 69 scan), still zero Glimmer.
- Pass 71 update: `GirlCompanions.luau` gained 14 guard strings for party spacing, stair clamp, idle settle and find plinth anchors; the current lane string count is 2823 (2809 at pass 70, 2792 at the pass 69 scan), still zero Glimmer.
- Pass 72 update: `GirlCompanions.luau` gained 9 guard strings for Great Tree route, travel arrival and card page overlay; the current lane string count is 2832 (2823 at pass 71, 2809 at pass 70, 2792 at the pass 69 scan), still zero Glimmer.
- Pass 77 update: `CardArt.luau` gained the Pass 77 `artFileExists` hook and its guard strings for installed local art; the current lane string count is 2839 (2832 at pass 72, 2823 at pass 71, 2809 at pass 70, 2792 at the pass 69 scan), still zero Glimmer.
- Pass 79 update: `CardArt.luau` gained the Pass 79 blank-ability `Ability` fallback strings; the current lane string count is 2844 (2839 at pass 77, 2832 at pass 72, 2823 at pass 71, 2809 at pass 70, 2792 at the pass 69 scan), still zero Glimmer.
- Pass 81 update: `CardArt.luau` gained 17 drawn-fallback strings for the family crest, first-letter badge and neutral edge helpers; the current lane string count is 2861 (2844 at pass 79, 2839 at pass 77, 2823 at pass 71, 2809 at pass 70, 2792 at the pass 69 scan), still zero Glimmer.
- Visible card page/detail strings: `GirlCardsClient.luau:705` `"YOUR CARDS"`, `:739` `"tap a card to flip"`, `:1388` `"CARD"`, `:2028` `"CARD - " .. detailName`, `:2031` `CardArt.LOCKED_TITLE` — none say Glimmer.
- Visible find/reveal strings: `GirlCardsClient.luau:264` prompt `"Take " .. name .. " - " .. rank .. " " .. rarity`, `:3110` `"her card is yours  -  tap to skip"`, `:3212` `"New card"`, `:3369` `"New card: " .. name .. "  -  tap"` — none say Glimmer.
- The award path says EXP: `WalletLogic.luau:10` names exp as `"EXP"`; `HudClient.luau:37` shows chip `"EXP"`; `HudClient.luau:48-51` reads `EXP = { "W_EXP", "BETA_EXP", "EXP" }`; `Save.luau:153` publishes `W_EXP`; `GirlCards.luau:443,449` writes shards and exp.
- The only lane currency-named strings are the two server failure prints (`GirlCards.luau:446` shards, `:452` exp), `FindGround.luau:113` `"Shard"`, and `Roster.luau:20,97` wallet keys/ability `"twelve more shards"`. None say Glimmer; the award uses EXP.

## Target 3 — legacy aliases in Config, Guidance and DiverIntro (report only)

For each alias: can it still put the word Glimmer in front of a player? **No.** All three are data/comment checks, not display strings. Edit nothing outside your lane; these files were read only.

- **`projects/hidden-gems-beta/src/shared/Config.luau:304`** — `-- 2026-12-19: EXP replaces Glimmer. A seam core cut pays this much EXP.` This is a Lua comment only, not a string, not read by any UI. Line 305 is `expPerSeamCut = 3`; `glimmerPerSeamCut` does not exist. This Config comment cannot put the word Glimmer in front of a player. **Cannot show Glimmer to a player.**
- **`projects/hidden-gems-beta/src/server/Guidance.luau:246`, `Guidance.luau:247`, `Guidance.luau:313` and `Guidance.luau:314`** — legacy boolean checks `part.glimmer == true` inside saved `awardPartial` data; they map `exp = (part.exp == true or part.glimmer == true)`. There is no quoted display string and no UI text; the old field is only accepted as a saved award flag. **Cannot show Glimmer to a player.**
- **`projects/hidden-gems-beta/src/server/DiverIntro.luau:159`** — `if not part.exp and not part.glimmer then wallet.add(player,"exp",20,"first partner") end`. This reads an old boolean flag and awards exp; it has no display string. **Cannot show Glimmer to a player.**

Report only: map-only legacy client copies under `projects/hidden-gems/Client/` (FieldBag, HudButtons, WalletHud, HudClient) still contain old `W_Glimmer`/Glimmer display text. They are outside the BETA lane and read-only Boofy HUD files, so they were not edited. The live BETA `HudClient.luau` uses EXP.

## Target 4 — lumen stays separate; drift guard covers all three keys

`Roster.luau:20-21` keeps all three wallet keys in one source: `Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }` and `Roster.firstFindAward = { shards = 25, exp = 3 }` (no lumen award). GirlCards awards only shards and exp, so a card award never touches lumen.

Changed `scripts/test/card_pass68_guard.py` so the permanent drift guard covers all three keys, shards, exp and lumen:
- Roster walletKeys exact triple and firstFindAward exact shards/exp with no lumen.
- GirlCards award uses exactly two Wallet.add calls on Roster.walletKeys shards/exp and must never reference `Roster.walletKeys.lumen` or add lumen.
- WalletLogic KINDS and NAMES name all three, blank holds all three, normalise loops all KINDS.
- Wallet ATTR maps all three (`W_Shards`, `W_EXP`, `W_Lumen`), push sets ATTR for each KINDS entry, fallback blank holds all three.
- Save blank wallet holds all three and push publishes `W_Shards`, `W_EXP` and `W_Lumen`; glimmer migration checks stay.
- HudClient CHIP_SOURCE reads `Shards = { "W_Shards", "BETA_Shards", "Shards" }`, `EXP = { "W_EXP", "BETA_EXP", "EXP" }` and `Lumen = { "W_Lumen", "BETA_Lumen", "Lumen" }` first; no `W_Glimmer`.
- Config uses `expPerSeamCut` and has no active glimmer key.

Checks run: a starting wallet `{ shards = 0, exp = 0, lumen = 7 }` becomes `{ shards = 25, exp = 3, lumen = 7 }` after a first-find award. Injected renames on Roster lumen key, WalletLogic KINDS, Wallet `ATTR.lumen`, Save `W_Lumen`, HudClient Lumen read path, or a GirlCards lumen award each make the guard fail.

## Checks and captures

- 20 fail-first rounds in `captures/card-audit-pass69/fail-first.log`.
- One real proof in `captures/card-audit-pass69/real-proof.log`.
- Card suite and count mirror results are recorded in the close-out and `captures/card-audit-pass69/card-suite.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Outside-lane notes (reported only)

- `Save.hydrate` still rejects non-table cards at `Save.luau:114`; not changed.
- `HG_TalkOpen` has no writer; not changed.
- HUD find toast is 16 against server 14; server 14 is right, keep server 14 and align HUD later; HUD untouched.
- Map-only legacy HUD files still mention Glimmer, reported above; BETA HUD read path uses EXP; read-only files untouched.
