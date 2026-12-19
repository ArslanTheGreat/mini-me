# Card audit pass 62 - 20 fresh fail-first phone card rounds (TEST ONLY)

Pass 62 follows card audit pass 61 (`b798906e9`) and keeps earlier passes intact. Pass 62 started on `b798906e9`; fix/tests commit `5162ef7dd`; fresh `origin/main` `b96ed8a66` (pickaxe feel passes 98-99, NPC audit pass 56 and map audit pass 57 plus their merges/docs) was merged keeping both sides in `f062d1ffd`; final count mirror `10149` (origin `10129` + 20 pass 62 tests). This pass is about the Android phone: all 43 names fit the card name row, card title and detail line at the narrowest supported phone width; ALL and every rank count after a filter switch and back; the companion returning once in the right place after B hide, page open, page close mid reveal and B again; and a locked card showing no art or girl name and opening nothing on tap. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Text fit for all 43 names at the narrowest phone width (rounds 01-03).** Checked every one of the 43 roster names, not a sample, at 280 px and 320 px. All 43 are two-word names. Every name fits the 76 x 32 card name row (wrapped to at most two lines at 12/13/14/16 px), the 84 x 32 card title row at 13 px, the detail title line `CARD - <name>` at 12 px (126 px available at 280, 166 px at 320) and the page heading (0.82 x inner width). Added `CardArt.NAME_FALLBACK = 12` and `CardArt.PHONE_MIN_W = 280`; the card title now keeps the whole name at the 12 px fallback instead of ending it with dots if an impossible future name fails the 13 px measurement. Existing real names stay at their measured sizes and no old fit token changed.
2. **ALL button and every rank count after a filter switch and back (rounds 04-08).** The rank button counts were computed only once when the buttons were built, and the ALL button had no count. Added `refreshTierCounts()`, which recomputes from `Roster.all` (never from filtered visible cards) and sets `ALL 43` plus `PRISM 2`, `RADIANT 4`, `LUSTROUS 7`, `POLISHED 12`, `ROUGH 18` and `RosterCount` / `RosterTotal` attributes. It runs in `refreshFilterStyles()` when the page reopens and at the start of `drawPageNow()`, so every filter switch and the return to ALL redraw with current roster numbers and no stale count from the old filter. Labels still fit the 69 px rank cell at 280 and 320 px.
3. **Companion on a phone: B hide, page open, close page mid reveal, B again (rounds 09-14).** Added `enforceSingleCards()`, which keeps one card per girl id and slot, disables and destroys duplicates, and destroys orphan `BasePart` anchors left in the companion folder. It runs at the end of `rebuildCards()` and in `redraw()` after any rebuild, so a reveal or state push cannot leave a double companion. When B turns the cards back on, `table.clear(smoothed)` clears the stale hidden trail so the returning companion snaps once to her right phone slot on the first visible frame instead of sliding from an old position. `closePage` still clears `EdgeMenu` without ending or faking the reveal, B during the reveal still toggles `cardsOn` while `overlayOpen()` keeps her hidden, and the RenderStepped loop shows only the first companion on a phone once the reveal closes.
4. **Locked card: no art, no girl name, only the lock look, and a tap opens nothing (rounds 15-20).** The locked face now hides the whole hero/portrait area (`hero.Visible = false`, neutral `FRAME` background), hides the rank token, neutralises the data top stripe, rarity/rank text colour and rank edge to stone/paper, and keeps only the locked placeholders and NOT MET/zone lines. The locked detail page also neutralises rank band, title accents, pill lead, rank badge edge, rank letter (`?`) and facts colour while keeping NOT MET, LOCKED, the zone hint, HIDDEN and the locked bond line. The locked grid button handler now absorbs the tap after drag/cooldown checks and returns without `claimCardTap`, `openDetail` or any party/count side effect. Old pass 51/61 pins that expected a locked tap to open detail were refreshed tests only for the intentional new rule; `CARD - NOT MET` and locked redaction stay intact.

## Outside-lane notes (reported only, not edited)

- **Save.hydrate non-table cards (still stands):** `Save.luau` is outside the allowed card lane and is not edited. `Save.hydrate` rejects a non-table `cards` value before `GirlCards.saved` can migrate it; the exact change (drop `"cards"` from the table assert list and nil a non-table `data.cards`) stays as written in `docs/CARD-AUDIT-PASS59.md`.
- **HG_TalkOpen no writer (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Not written by this pass.
- **HUD toast 16 vs server 14 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD to 14; HUD files not edited.

## Call coverage and owner notes

- Changed BETA/map pairs are byte-identical with `cmp`: `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau`. `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` and `Roster.luau` were not edited by pass 62. Card style rules untouched: no tween, no gold, no purple, no rainbow, no glow, no halo, BuilderSans only, stone 186,176,158, ink 23,19,16, one `TextScaled=true`, companion hides with B.
- `Save.luau`, any HUD file, `TalkBox.luau`, `NpcTalk.luau`, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine and card art files untouched by this pass. `SAVE-LOCK.md` untouched.
- **Owner Studio Play check owed:** one real check on Arslan's Android phone (or TahaLaptop Studio Play emulation) of the checklist below plus earlier pass checklists. Pass 59 first-find award 25 Shards + 3 Glimmer once and repeat find zero still needs owner confirmation.

## Checks

- Clean base `b798906e9`: 20 pass 62 tests failed first, `Ran 20 tests FAILED (failures=20)` (`captures/card-audit-pass62/fail-first.log`).
- Focused pass 62 after fix: `Ran 20 tests OK` (`captures/card-audit-pass62/focused.log`).
- Card suite: `Ran 1378 tests OK (skipped=34)` (`captures/card-audit-pass62/card-suite.log`).
- Fresh `origin/main` fetch before push: `origin/main` had advanced to `b96ed8a66` (pickaxe feel passes 98-99, NPC audit pass 56 and map audit pass 57 plus their merges/docs) and was merged keeping both sides in `f062d1ffd`; both sides kept.
- Merged tree after `f062d1ffd`: focused pass 62 `Ran 20 tests OK`, card suite `Ran 1378 tests OK (skipped=34)` (`captures/card-audit-pass62/focused-merged.log`, `captures/card-audit-pass62/card-suite-merged.log`).
- Count mirror: final `10149` Python tests (origin `10129` + 20 pass 62 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on the Android phone (one real check is enough)

1. Open a few cards, including Rook Halloway and Brannoc Wisp: the name is whole on the collection card, the detail title line and the detail heading at the narrowest phone screen, with no dots or cut letters.
2. Pick a rank filter, then tap ALL: ALL is selected, all cards return, and ALL plus every rank button show 43, 2, 4, 7, 12 and 18 matching the roster with no old filtered number left over.
3. Press B to hide the companion, open cards, close the page while a reveal is playing, then press B again: she comes back once in her usual right-hand phone spot after the reveal, with no second copy.
4. Look at locked cards and their details: only the lock look shows, with no portrait art and no girl name; tap a locked card and nothing opens.
5. Confirm pass 59 first-find 25 Shards + 3 Glimmer once and repeat find zero, and earlier pass Play checks remain owed.
