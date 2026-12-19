# Card audit pass 60 - 20 fresh fail-first card-page-under-background-events rounds (TEST ONLY)

Pass 60 follows card audit pass 59 (`67be96798`) and keeps earlier passes intact. Pass 60 started on `67be96798`; fix/tests commit `a69c6c710`; origin/main advanced to `5561ecbd3` (pickaxe feel pass 97 and merged pass 97/pass 59 records) and was merged keeping both sides in `e0b598874`; origin/main later advanced to `5355b1b0d` (BETA v900 mining sync, board entry and temp v900 cleanup) and was merged keeping both sides in `43caec054`; final count mirror `9989`. The goal was the card page while it is open and something else happens behind it: a second find during a reveal, a filter change while scrolled deep then close/reopen, B during a reveal then B again, and a party swap that removes the open detail girl. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Second find tapped while a reveal is up (rounds 01-05).** `announceCard` already kept the first girl and queued a different second find once in `pendingAfter`, and `playReveal` already refused a second open while the cinema was visible; the server duplicate guard already returned before awarding or persisting a second time. The gap was at reveal end: `endReveal` cleared `pendingGirl` but did not promote a find waiting in `pendingAfter` when `pendingGirl` was nil. Added the same promotion block used by the chip tap in `endReveal` before the deferred `pendingPageRefresh` flush: `if pendingGirl == nil and #pendingAfter > 0 then local nextId = table.remove(pendingAfter, 1); announceCard(nextId) end`. The first girl stays open, the second find opens once after it, and duplicate taps are ignored by the queue and server guard.
2. **Filter changed while scrolled deep, then closed and reopened (rounds 06-10).** `closePage` already reset scroll, and the filter chip handlers already applied selected styles and scroll reset, but `openPage` did not reapply the chosen tier and family chip styles before drawing. Added a `refreshFilterStyles()` helper that reapplies the selected tier stone rim, bold font, fill and tier mark and the selected family paper rim, bold font, fill and filter mark; `openPage` now calls `refreshFilterStyles()` and `scrollTopForFilter()` after `page.Visible = true` / `syncRevealChip()` and before `layoutFilters()` / `drawPageNow()`. `drawPageNow` now publishes `FilteredMet`, `FilteredTotal`, `TierFilter` and `FamilyFilter` attributes on `countLabel` beside the existing roster attributes, and the filtered count uses the real roster tier counts (Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18).
3. **B pressed during a reveal, then B again (rounds 11-15).** The old guard returned before `cardsOn = not cardsOn` whenever any overlay was open, so B did nothing during a reveal. Added `revealOverlayOpen()`, which recognizes only `HG_RevealCardOpen` and the visible `GirlCards.Reveal` object, and changed the B guard to `if overlayOpen() and not revealOverlayOpen() then return end`. B now toggles `cardsOn` during a reveal; `cardsVisible()` and `applyCardVisibility()` still use `cardsOn and not overlayOpen()`, so cards stay hidden under the reveal, and the second B restores them when the reveal ends. The B handler does not call `playReveal`, `RevealEv` or `endReveal`, so the reveal never replays. Talk boxes and all other non-reveal overlays still block B. The old pass 43 round 12 and pass 44 round 12 pins were refreshed for the intentional guard change.
4. **Party swap removes the girl whose detail card is open (rounds 16-20).** `GirlCompanions.sanitizeState` now builds a `known` map from the fresh girls and keeps a party id only when `known[id]` is true, while keeping the exact old type-and-empty guard line. `drawEdge` now accepts a girl only when `type(g) == "table" and g.id == party[i]`, so a removed id can never draw an edge card or the wrong companion. `refreshAllNow` now checks an open detail card with `detailStillReal = girlById(detailGirlId) ~= nil`; when the girl is missing or the id is stale it clears `detailGirlId`, resets the title to `CARD`, hides the detail, clears the detail card and page and resets detail scroll, then the existing valid-id guard only calls `openDetail(detailGirlId)` for a still-present girl. No nil girl and no wrong companion remain.

## Outside-lane notes (reported only, not edited)

- **Save.hydrate non-table cards (still stands):** `Save.luau` remains outside the allowed card lane and is not edited. `Save.hydrate` rejects a non-table `cards` value before `GirlCards.saved` can migrate it; the exact change (drop `"cards"` from the table assert list and nil a non-table `data.cards`) stays as written in `docs/CARD-AUDIT-PASS59.md`.
- **HG_TalkOpen no writer (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Not written by this pass.
- **HUD toast 16 vs server 14 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD to 14; HUD files not edited.

## Call coverage and owner notes

- Changed BETA/map pairs are byte-identical with `cmp`: `GirlCardsClient.luau` and `GirlCompanions.luau`; `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau`, `Roster.luau` and `CardArt.luau` were not edited by pass 60. `CardArt.luau` and all card art/style rules untouched.
- Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine and `SAVE-LOCK.md` untouched by this pass. Origin merge `e0b598874` kept pickaxe feel pass 97 and earlier card work from both sides.
- **Owner Studio Play check owed:** one real TahaLaptop Studio Play check of the checklist below plus earlier pass checklists. Pass 59 first-find award 25 Shards + 3 Glimmer once and repeat find zero still needs owner confirmation.

## Checks

- Clean base `67be96798`: 20 pass 60 tests failed first, `Ran 20 tests FAILED (failures=20)` (`captures/card-audit-pass60/fail-first.log`).
- Focused pass 60 after fix: `Ran 20 tests OK` (`captures/card-audit-pass60/focused.log`).
- Card suite before merge: `Ran 1338 tests OK (skipped=34)` (`captures/card-audit-pass60/card-suite.log`).
- Origin/main `5561ecbd3` merged keeping both sides in `e0b598874`, then origin/main `5355b1b0d` merged keeping both sides in `43caec054`; merged tree focused pass 60 `Ran 20 tests OK`, card suite `Ran 1338 tests OK (skipped=34)` (`captures/card-audit-pass60/focused-merged.log`, `captures/card-audit-pass60/card-suite-merged.log`).
- Count mirror: final `9989` Python tests on merged tree (origin `9969` + 20 pass 60 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on TahaLaptop (one real check is enough)

1. Tap two find plinths during one reveal: the first girl stays on the reveal, the second opens only after it ends once, and neither girl is lost or counted twice.
2. Set a tier or family filter, scroll deep, close the cards page and reopen it: it opens at the top with the chosen filter visibly selected and the filtered count matching the real roster count for that rank.
3. Press B during a reveal: cards stay hidden under the reveal; press B again: cards return the same and the reveal does not replay.
4. Open a girl detail card, then swap her out of the party: her card closes clean with no nil girl and no wrong companion.
5. Confirm pass 59 first-find 25 Shards + 3 Glimmer once and repeat find zero, and pass 58 plus earlier pass Play checks remain owed.
