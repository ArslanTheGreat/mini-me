# Card Audit Pass 68 — first find currency and the exp drift guard

Base: `55971c75a` (Card Audit Pass 67). This is TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish.
Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. The 29 non-mine card audit is intact.

## Target 1 — what the first find really pays today

No guessing: the first find really pays **25 Shards and 3 EXP**. The Shards award writes the live key `shards`; the second award writes the live key `exp`. It does **not** pay Glimmer. Glimmer was renamed to EXP at the origin, and **glimmer no longer exists as an active currency**.

Live wallet and save currency keys:

- `projects/hidden-gems-beta/src/shared/WalletLogic.luau:8` — `WalletLogic.KINDS = { "shards", "exp", "lumen" }`.
- `projects/hidden-gems-beta/src/shared/WalletLogic.luau:10` — `WalletLogic.NAMES = { shards = "Shards", exp = "EXP", lumen = "Lumen" }`.
- `projects/hidden-gems-beta/src/shared/WalletLogic.luau:12-14` — `WalletLogic.blank()` returns `{ shards = 0, exp = 0, lumen = 0 }`.
- `projects/hidden-gems-beta/src/server/Wallet.luau:15` — `local ATTR = { shards = "W_Shards", exp = "W_EXP", lumen = "W_Lumen" }`.
- `projects/hidden-gems-beta/src/server/Wallet.luau:60-77` — `Wallet.add` adds to the live kind; line 66 `if ok and kind == "exp" then` mirrors `p.exp` at lines 67-71, then line 76 calls `Wallet.push(player)`.
- `projects/hidden-gems-beta/src/server/Wallet.luau:107-109` — `Wallet.push` loops `Logic.KINDS` and calls `player:SetAttribute(ATTR[kind], wallet[kind])`, so EXP publishes attribute `W_EXP`.
- `projects/hidden-gems-beta/src/server/Save.luau:88` — blank wallet is `{ shards = 0, exp = 0, lumen = 0 }`.
- `projects/hidden-gems-beta/src/server/Save.luau:118-127` — old `p.wallet.glimmer` and old top-level `p.glimmer` migrate into `p.wallet.exp`, then `Logic.normalise` drops any unknown key.
- `projects/hidden-gems-beta/src/server/Save.luau:153` — `player:SetAttribute("W_EXP", p.wallet.exp or 0)` in `pushProfile`.
- `projects/hidden-gems-beta/src/client/HudClient.luau:48-51` — `CHIP_SOURCE` reads `Shards = { "W_Shards", "BETA_Shards", "Shards" }`, `EXP = { "W_EXP", "BETA_EXP", "EXP" }`, `Lumen = { "W_Lumen", "BETA_Lumen", "Lumen" }`; `HudClient.luau:50` is the EXP read row; lines 55-68 read those player attributes.
- `projects/hidden-gems-beta/src/shared/Config.luau:304-305` — `EXP replaces Glimmer. A seam core cut pays this much EXP.` / `expPerSeamCut = 3`.
- `projects/hidden-gems-beta/src/server/GirlCards.luau:31-32` — `FIRST_FIND_SHARDS = Roster.firstFindAward.shards`, `FIRST_FIND_EXP = Roster.firstFindAward.exp` (25 and 3).
- `projects/hidden-gems-beta/src/server/GirlCards.luau:443` — `Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)`.
- `projects/hidden-gems-beta/src/server/GirlCards.luau:449` — `Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)`.

Glimmer is only a legacy migration/read alias in Save.luau, Wallet.luau, Guidance.luau, DiverIntro.luau and the Config comment. There is no `glimmer` key in `WalletLogic.KINDS`, no `W_Glimmer` attribute in Wallet, Save or HudClient, and `Wallet.add(player, "glimmer", ...)` is refused because normalise keeps only shards/exp/lumen. The earlier line that told the owner Glimmer was wrong; the award is 25 Shards and 3 EXP under key `exp`.

## Target 2 — prove the award lands

Proof tests are `scripts/test/test_card_pass68_round04.py` through `round07.py`, `round14.py`, with shared models in `scripts/test/card_pass68_pin.py`.

1. **A take pays the real live key.** `GirlCards.awardFirstFind` calls `Wallet.add` with `Roster.walletKeys.shards` and `Roster.walletKeys.exp`, both mapped to the live `WalletLogic.KINDS` names `shards` and `exp`. The model take pays wallet `{ shards = 25, exp = 3, lumen = 0 }`; `Wallet.add` increments `wallet.exp` and mirrors `p.exp`. A `glimmer` award is refused.
2. **The value is visible through the same path the HUD reads.** `Wallet.push` sets attribute `ATTR["exp"] = "W_EXP"`, `Save.pushProfile` sets `player:SetAttribute("W_EXP", p.wallet.exp or 0)`, and `HudClient` `CHIP_SOURCE.EXP` reads `"W_EXP"` first. The model take publishes `W_EXP = 3` and the HUD read path returns 3.
3. **A save written before the rename still loads the value under the new key.** `Save.luau:118-127` reads old `p.wallet.glimmer` (line 119) and old top-level `p.glimmer` (line 124), writes `p.wallet.exp`, and normalises; `Wallet.luau:28-40` does the same repair. The old-save model `{shards=5, glimmer=7, lumen=0}` loads as `{shards=5, exp=7, lumen=0}`, and a top-level `glimmer=20` loads as `exp=20`.

Save written before the rename: old Glimmer lands in the new `exp` key and is visible to the HUD as `W_EXP`.

## Target 3 — Glimmer vs EXP reference report (report only)

Every place glimmer is still referenced in your lane, and every place exp is used instead:

- **Lane glimmer references: 0** in `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` and `Roster.luau`.
- **Lane exp uses** (exact lines):
  - GirlCards.luau:30 — `-- Pass 59: a first find pays Shards and EXP once; a repeat find pays nothing.`
  - GirlCards.luau:31 — `local FIRST_FIND_SHARDS = Roster.firstFindAward.shards`
  - GirlCards.luau:32 — `local FIRST_FIND_EXP = Roster.firstFindAward.exp`
  - GirlCards.luau:432 — `-- Pass 59: first find pays Shards and EXP through the Wallet once. A repeat find never calls this.`
  - GirlCards.luau:437 — `if not okWallet or type(Wallet) ~= "table" or type(Wallet.add) ~= "function" then`
  - GirlCards.luau:443 — `return Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)`
  - GirlCards.luau:449 — `return Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)`
  - Roster.luau:20 — `Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }`
  - Roster.luau:21 — `Roster.firstFindAward = { shards = 25, exp = 3 }`
- **Outside-lane legacy glimmer references** (read-only, report only; do not edit Save.luau, the HUD or Gemkin data; Save.luau, HUD and Gemkin data untouched):
  - projects/hidden-gems-beta/src/server/Wallet.luau:28 — `-- 2026-12-19: an old save may still carry Glimmer. Move it into EXP once, never error.`
  - projects/hidden-gems-beta/src/server/Wallet.luau:30 — `local legacyG = p.glimmer`
  - projects/hidden-gems-beta/src/server/Wallet.luau:35 — `local old = p.wallet.glimmer`
  - projects/hidden-gems-beta/src/server/Save.luau:117 — `-- 2026-12-19: migrate an old Glimmer balance into EXP once. Never error on junk.`
  - projects/hidden-gems-beta/src/server/Save.luau:119 — `local old = p.wallet.glimmer`
  - projects/hidden-gems-beta/src/server/Save.luau:124 — `if type(p.glimmer) == "number" and p.glimmer == p.glimmer and p.glimmer ~= math.huge and p.glimmer ~= -math.huge and p.glimmer > 0 then`
  - projects/hidden-gems-beta/src/server/Save.luau:125 — `p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))`
  - projects/hidden-gems-beta/src/shared/Config.luau:304 — `-- 2026-12-19: EXP replaces Glimmer. A seam core cut pays this much EXP.`
  - projects/hidden-gems-beta/src/server/Guidance.luau:246 — `if type(part) == "table" and (part.dust == true or (part.exp == true or part.glimmer == true)) then`
  - projects/hidden-gems-beta/src/server/Guidance.luau:247 — `awardPartial[key] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }`
  - projects/hidden-gems-beta/src/server/Guidance.luau:313 — `if type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS + 1 and type(part) == "table" and (part.dust == true or (part.exp == true or part.glimmer == true)) then`
  - projects/hidden-gems-beta/src/server/Guidance.luau:314 — `s.awardPartial[i] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }`
  - projects/hidden-gems-beta/src/server/DiverIntro.luau:159 — `if not part.exp and not part.glimmer then wallet.add(player,"exp",20,"first partner") end`

## Target 4 — one source and drift guard

`Roster.luau:19-21` now holds the one source: `Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }` and `Roster.firstFindAward = { shards = 25, exp = 3 }`. `GirlCards.luau` reads both values from Roster, and no longer hardcodes `"shards"` or `"exp"` in `Wallet.add`.

`scripts/test/card_pass68_guard.py` is the drift guard. It checks that Roster, GirlCards award, WalletLogic `KINDS`/`NAMES`, Wallet `ATTR` and `Wallet.add`, Save hydrate/push, HudClient `CHIP_SOURCE.EXP` and Config all agree on `exp` / `W_EXP`. It returns an error if any side drifts, including a hardcoded award key, a missing glimmer migration, a changed HUD read path or `W_Glimmer`. `scripts/test/test_card_pass68_currency_guard.py` runs it permanently, and `round12.py` proves it fails on injected mismatches so the card award, the save and the HUD read can never disagree on the currency name again.

## Files changed

- `projects/hidden-gems-beta/src/shared/Roster.luau` and map copy `projects/hidden-gems/Shared/Roster.luau` (byte-identical): wallet keys and first-find award source.
- `projects/hidden-gems-beta/src/server/GirlCards.luau` and map copy `projects/hidden-gems/Server/GirlCards.luau` (byte-identical): award reads Roster.
- `scripts/test/test_card_pass59_round02.py`, `round03.py`: update the old exact pins to the Roster source.
- `scripts/test/card_pass68_pin.py`, `card_pass68_guard.py`, `test_card_pass68_round01.py` through `round20.py`, `test_card_pass68_currency_guard.py`: pass 68 tests and drift guard.
- `docs/CARD-AUDIT-PASS68.md`: this report.

## Outside-lane notes (reported only)

- `Save.hydrate` rejects non-table card data at line 114 with `assert(data[key] == nil or type(data[key]) == "table", "Bad "..key)`; not changed.
- `HG_TalkOpen` has no writer in the live tree; reported only.
- HUD toast is 16 against server 14 where server 14 is right; reported only, HUD untouched.
- Save.luau, the HUD files and Gemkin data were read only; do not edit Save.luau, HUD or Gemkin data.
