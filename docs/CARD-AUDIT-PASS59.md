# Card audit pass 59 - 20 fresh fail-first find claim, duplicate find, old save and plinth name/rank rounds (TEST ONLY)

Pass 59 follows card audit pass 58 (`71900b852`) and keeps earlier passes intact. Pass 59 started on `71900b852`; origin/main later advanced to `3cf6e494d` (BETA v885/v900 sync, pickaxe feel pass 96, NPC audit pass 54) and was merged keeping both sides in `aa5f60d32`; fix/tests commit `d608a117b`; final count mirror `9949`. The reviewer asked for saving and duplicate-find coverage plus the 13 find plinths not covered yet. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **First find award vs repeat find (rounds 01-05).** `GirlCards.meet` unlocked a card and saved, but paid no Shards or EXP, while the card system had no first-find award. Added `FIRST_FIND_SHARDS = 25`, `FIRST_FIND_EXP = 3`, and `awardFirstFind(player, g)`, which adds both through `Wallet.add` with source `first find <id>` under pcall guards and logs a skip if Wallet is missing or errors. The existing duplicate guard `if s.met[girlId] == true then return true end` stays first, so a repeat find pays nothing, writes nothing, and cannot count the girl twice. `awardFirstFind` runs after `s.met[girlId] = true` and before `push`/`persist`, once per real find. The 25 Shards / 3 EXP values are a pass assumption that mirrors the existing 25-Shard duplicate refund and 3 EXP seam cut; the owner should confirm or set the final numbers.
2. **Duplicate, double and third tap after reveal (rounds 01, 06).** Server side keeps one unlock/count/save per girl through the first guard. Client side the reveal chip handler now starts with `if not revealChip.Visible then return end`, so a hidden chip ignores repeat or third taps after the reveal opens and cannot promote the queue or reopen a reveal under the cinema.
3. **Find claimed while the save is still loading on cold boot (rounds 07-08).** `saved(player)` now waits through `Save.profile(player)` as before, then checks `type(profile) ~= "table"` and returns `nil, Save` before reading `.cards`; it no longer indexes `profile.cards` on a bad profile. The caller `of` already treats nil as unavailable and `persist` only writes when Save is present.
4. **Saved card list naming a girl the roster no longer has (rounds 14-15).** `normalizeSavedFlagList` now builds a fresh flag map from `Roster.all` only (plus legacy ids), so unknown ids such as `ghost` cannot survive in `met` or `revealed`; `saved` still rebuilds `met`, `bond`, `mode`, `revealed` per current roster row. The party loop keeps only ids where `Roster.byId[id]` and `c.met[id] == true`, never grants ownership, and falls back to starter `mica`.
5. **Save file written by an older pass with a different shape (rounds 09-15).** Added `LEGACY_IDS = { miner = "mica", fighter = "pippa" }` and `knownCardId`. `saved` now migrates old keyed ids, array-shaped `met`/`revealed` lists of id strings, a flat numeric `bond` onto the starter (then clamped to the girl's bar), and a comma-separated party string such as `"fighter,tavi"` into a list before `orderedListIds(rawParty)` and party cleaning. Old mode strings (`chibi`) still normalize to `"card"`, the only allowed mode.
6. **Find reports the right girl name and rank letter (rounds 16-20).** `Cards.finds()` rows now carry `rank` and `rarity` beside `id` and `name`; `FindTruth.report` prints `| rank <letter> |` between the name and check coordinates, and the FindTruth label prints `name - rank`; the world `Find label` prints `name - rank rarity` (for example `Sable Vane  -  S Prism`). All 14 mine plinths were checked: the eight `cave` mine-mouth plinths (`ysolde` A, `corin` A, `rook` B, `fen` C, `nan` D, `tobit` D, `wren` D, `bree` D) and the six `deep` bottom-of-mine plinths (`sable` S, `ines` A, `tamsin` B, `odile` C, `elska` D, `lyn` D). That covers the 13 previously uncovered plinths plus `sable`.

## Outside-lane save file change (reported only, not edited)

`Save.luau` is outside the allowed card lane, so it was not edited. `Save.hydrate` currently rejects any non-table `cards` value before `GirlCards.saved` can migrate it. Exact change I would make in `projects/hidden-gems-beta/src/server/Save.luau` and its map copy:

- In the assert loop `for _,key in {"inventory","equipped","cores","gems","cards","well","wallet"} do`, remove `"cards"` from that table, then add after the loop:
  ```lua
  if data.cards ~= nil and type(data.cards) ~= "table" then
      p.cards = nil
  end
  ```
  This lets an old save whose `cards` value is a string, boolean or number load instead of failing the whole profile; `GirlCards.saved` already replaces a missing or non-table `profile.cards` with `blank()`.

## Call coverage and owner notes

- Changed BETA/map pairs are byte-identical with `cmp`: `GirlCards.luau`, `FindTruth.luau`, `GirlCardsClient.luau`. `Roster.luau` and `CardArt.luau` untouched.
- Card art and style rules untouched; `CardArt.luau` not edited. Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, Boofy's 13 read-only HUD files, movement and mine untouched. `SAVE-LOCK.md` untouched.
- **Owner note 1 (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Not written by this pass.
- **Owner note 2 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD toast to 14; HUD files not edited.
- **Owner decision wanted:** confirm the first-find award values 25 Shards and 3 EXP, and whether repeat finds should pay a small duplicate refund instead of zero (Deep Well duplicate refund is 25 Shards; this pass pays repeat finds nothing to avoid double counts).

## Checks

- Clean base `71900b852`: 20 pass 59 tests failed first, `Ran 20 tests FAILED (failures=16, errors=4)` (the 4 errors are helper reads of missing new award text; every round was red) (`captures/card-audit-pass59/fail-first.log`).
- Focused pass 59 after fix: `Ran 20 tests OK` (`captures/card-audit-pass59/focused.log`).
- Card suite before merge: `Ran 1318 tests OK (skipped=34)` (`captures/card-audit-pass59/card-suite.log`).
- Origin/main `3cf6e494d` merged keeping both sides in `aa5f60d32`; merged tree focused pass 59 `Ran 20 tests OK`, card suite `Ran 1318 tests OK (skipped=34)` (`captures/card-audit-pass59/focused-merged.log`, `captures/card-audit-pass59/card-suite-merged.log`).
- Count mirror: final `9949` Python tests on merged tree (origin `9929` + 20 pass 59 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on TahaLaptop (one real check is enough)

1. Walk to a find plinth and unlock a girl for the first time: wallet should rise by 25 Shards and 3 EXP once; stand there for several ticks / leave and return: no second award and the count stays one.
2. Join a fresh server and claim a find before the save finishes loading: the unlock should wait for the saved profile and then apply once, not duplicate.
3. Rejoin with an old save that names a removed girl or uses old `miner`/`fighter` ids or a comma party string: no removed girl appears, legacy ids map to Mica/Pippa where valid, and party seats stay valid.
4. Read a mine find label and the FindTruth report row for one of the 14 mine plinths (for example Sable Vane S Prism or Ysolde Fen A Radiant): name and rank letter should match the collection card.
5. Confirm the owner values for first-find Shards/EXP and repeat-find payout, and pass 58 plus earlier pass Play checks remain owed.
