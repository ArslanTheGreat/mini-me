# Card audit pass 58 - 20 fresh fail-first collection page, filter scroll, pending reveal and saved party rounds (TEST ONLY)

Pass 58 follows card audit pass 57 (`d5ae7c61b`) and keeps earlier passes intact. Pass 58 started on `d5ae7c61b`; origin/main was fetched fresh at the start and was unchanged; fix/tests commit `40b77dee4`. 20 fresh fail-first rounds cover `GirlCardsClient.luau`, `GirlCards.luau` and `Roster.luau`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Collection page uses the canonical 43-girl roster (rounds 01-05).** `drawPageNow` previously built cards and counts from `state.girls` as received. A partial, missing, duplicate or malformed state list could change the total and add/remove cards. The page now overlays state by id on `Roster.all` into a canonical 43-row list, keeps roster order and family/rarity fields, counts `met / 43`, and sets `RosterTotal` and `FoundCount` attributes. Family counts come from `Roster.familyCounts`: Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7 (sum 43); filter chips prefer that table and keep the scan fallback (rounds 10-12).
2. **Filter chip paging and scroll ends (rounds 06-09).** Choosing a tier or family chip now calls `scrollTopForFilter` before redrawing. `drawPageNow` ends with `clampCollectionScroll`, so Prism (2 cards, 1 row) sits at the top and Rough (18 cards, 9 two-column rows at 320 px) clamps to a valid bottom. The helper uses finite guards and `CardArt.scrollClamp`.
3. **Pending reveal cannot hold the queue forever (rounds 13-16).** Added `PENDING_TTL = 8`, `pendingSince`, and `pendingExpired()`. A pending reveal whose girl data never loads expires on chip tap, logs the skip, clears the chip and promotes the next queued card. `announceCard` also clears an expired front before claiming the chip. A successful `playReveal` clears the timer.
4. **Party swap during an open reveal (rounds 17-18).** `refreshAllNow` now defers page/detail redraw while the reveal cinema is visible and sets `pendingPageRefresh`; `ChangedEv` still stores the fresh party state first. `endReveal` hides the cinema and flushes the deferred refresh.
5. **Saved party after rejoin (rounds 19-20).** `saved()` previously set `c.met[id] = true` for every saved party id, unlocking cards the player did not own. It now removes that grant and keeps only party ids where `Roster.byId[id]` and `c.met[id] == true`; an all-unowned saved party falls back to starter `mica` through `cleanPartyList`. Old pins `test_card_pass50_round17.py` and `test_card_pass53_round15.py` were refreshed for the removed grant.

## Call coverage and owner notes

- `GirlCardsClient.luau`, `GirlCards.luau` and `Roster.luau` are byte-identical in BETA and map copies with `cmp`. `CardArt.luau` and card style rules untouched.
- **Owner note 1 (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Not written by this pass.
- **Owner note 2 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD toast to 14; HUD files not edited.
- Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine, save, SAVE-LOCK and card art untouched.

## Checks

- Clean base `d5ae7c61b`: 20 pass 58 tests failed first, `Ran 20 tests FAILED (failures=20)` (0 errors) (`captures/card-audit-pass58/fail-first.log`).
- Focused pass 58 after fix: `Ran 20 tests OK` (`captures/card-audit-pass58/focused.log`).
- Card suite after fix: `Ran 1298 tests OK (skipped=34)` (`captures/card-audit-pass58/card-suite.log`).
- Count mirror: `9889` before origin merge (9869 base + 20 new tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on TahaLaptop (one real check is enough)

1. Open the card page with a slow/missing state or full collection: confirm the page still shows 43 slots, the counter is against 43, and family chips read EMBER 8, TIDE 8, VERDANT 8, GALE 7, UMBRA 5, RADIANT 7.
2. Scroll to the bottom, tap PRISM and ROUGH chips: page jumps to top, Prism shows 2 cards and Rough scrolls to the last card with no clipping.
3. Trigger two reveals where one girl never loads: tap the chip after the TTL (8 s), confirm the stuck card is skipped and the next queued card shows instead of blocking forever.
4. Swap/rotate the party while a reveal is open: confirm the reveal stays open and the page/party updates after the cinema ends.
5. Rejoin with a saved party that names an unowned card: confirm the unowned card stays locked and drops from the party, and an all-unowned party falls back to Mica.
