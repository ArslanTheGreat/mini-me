# Card audit pass 61 - 20 fresh fail-first phone card page rounds (TEST ONLY)

Pass 61 follows card audit pass 60 (`4c9e1435b`) and keeps earlier passes intact. Pass 61 started on `4c9e1435b`; fix/tests commit `1c3d92afa`; origin/main advanced to `d9f534ebd` (map audit pass 56 and NPC audit pass 55 close-outs and merges) and was merged keeping both sides in `b7c36906c`; final count mirror `10049`. This pass is about the phone because Arslan plays on Android: a fast double tap on a card, the narrow filter row, a drag to scroll, and opening the page while a talk prompt is open. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Fast double tap on a card on a phone (rounds 01-05).** Card buttons had no in-flight or debounce guard. A met card tap yields in `PartyFn:InvokeServer`, so a second fast tap could fire before the detail opened, and a locked tap relied only on the detail overlay appearing first. Added `CARD_TAP_DEBOUNCE = 0.45`, `cardTapBusy`, `cardTapLastId`, `cardTapLastAt`, `cardTapToken`, `claimCardTap(girlId)` and `releaseCardTap()`. `claimCardTap` refuses while busy, refuses while any detail is visible, and refuses a same-girl repeat inside the debounce window, then sets the busy lock, records the girl and time, and starts a one-second token-guarded fallback unlock. The met grid, locked grid and party edge card handlers now call `claimCardTap(girl.id)` before invoking the party or opening detail and call `releaseCardTap()` after `openDetail(girl)`. The first tap always opens one detail; the second fast tap cannot open another.
2. **Narrow phone filter row and close button (rounds 06-10).** `layoutFilters` computed rank rows from `screenW`, but the `UIGridLayout`s did not pin `FillDirectionMaxCells`, so a narrower actual width could wrap into an extra row outside the reserved bar height. The old 58 px cell minimum also truncated rank labels with their counts on a 280 px phone (`LUSTROUS 7` needs about 62.9 px). Added `FILTER_LABEL_MIN_W = 69`, a label-aware `labelCols` cap for rank cells, a 69 px minimum cell width guard, `tierLayout.FillDirectionMaxCells = tierCols` and `filterLayout.FillDirectionMaxCells = cols`. `CardArt.filterLayoutMetrics` now uses the same 69 px label minimum while keeping the 58 px touch floor. At 280, 320, 360 and 430 px all five rank buttons plus ALL wrap inside their reserved rows at 44 px tall and at least 69 px wide, and the rank row starts at y 52, below the 41 px bottom of the close touch pad, so no button overlaps the close button.
3. **Drag on the page to scroll (rounds 11-15).** The drag tracker already cancelled active drags with `TOUCH_DRAG_PX = 12` and `touchDragMoved`, but a second finger during a drag reset the start and moved flag, and release had no cooldown. Added `TOUCH_TAP_COOLDOWN = 0.15`, `touchDragInput`, `touchDragEndedAt` and `touchDragCooldown()`. `InputBegan` now starts tracking only when `touchDragStart == nil`, so a second finger cannot reset the drag. `InputEnded` stamps `touchDragEndedAt = os.clock()` when the gesture moved before clearing the start and input. All three card handlers now check `if touchDragMoved then return end` and then `if touchDragCooldown() then return end`, so an active drag and the release frame never count as a tap and never open a card.
4. **Opening the page while a talk prompt is open (rounds 16-20).** `openPage` closed panels and the bag but did not close the talk prompt itself; it relied on TalkBox seeing `EdgeMenu` on a later Heartbeat. Added `closeTalkPrompt()`, which requires the sibling `TalkBox` with a 0.5 second wait and calls its own `talkBox.hide()` inside pcall. `openPage` now calls `closeTalkPrompt()` after the bag close and before `EdgeMenu = "CARDS"` and `page.Visible = true`, so the prompt closes cleanly through its normal server `closed` message and walk restore before the page draws. The reveal guard still runs first. `closePage` clears `EdgeMenu` as before, so the B overlay is not left blocked and no talk prompt is stuck. `TalkBox.luau`, `NpcTalk.luau` and all HUD files were not edited.

## Outside-lane notes (reported only, not edited)

- **Save.hydrate non-table cards (still stands):** `Save.luau` is outside the allowed card lane and is not edited. `Save.hydrate` rejects a non-table `cards` value before `GirlCards.saved` can migrate it; the exact change (drop `"cards"` from the table assert list and nil a non-table `data.cards`) stays as written in `docs/CARD-AUDIT-PASS59.md`.
- **HG_TalkOpen no writer (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Pass 61 did not add one; the page closes the real talk box through `TalkBox.hide()`.
- **HUD toast 16 vs server 14 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD to 14; HUD files not edited.

## Call coverage and owner notes

- Changed BETA/map pairs are byte-identical with `cmp`: `GirlCardsClient.luau` and `CardArt.luau`. `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` and `Roster.luau` were not edited by pass 61. Card style rules untouched: no tween, no gold, no purple, no rainbow, no glow, no halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled=true, companion hides with B.
- `TalkBox.luau`, `NpcTalk.luau`, `Save.luau`, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine and `SAVE-LOCK.md` untouched by this pass. Origin merge `b7c36906c` kept map audit pass 56 and NPC audit pass 55 work and earlier card passes from both sides.
- **Owner Studio Play check owed:** one real check on Arslan's Android phone (or TahaLaptop Studio Play emulation) of the checklist below plus earlier pass checklists. Pass 59 first-find award 25 Shards + 3 Glimmer once and repeat find zero still needs owner confirmation.

## Checks

- Clean base `4c9e1435b`: 20 pass 61 tests failed first, `Ran 20 tests FAILED (failures=20)` (`captures/card-audit-pass61/fail-first.log`).
- Focused pass 61 after fix: `Ran 20 tests OK` (`captures/card-audit-pass61/focused.log`).
- Card suite before merge: `Ran 1358 tests OK (skipped=34)` (`captures/card-audit-pass61/card-suite.log`).
- Origin/main `d9f534ebd` merged keeping both sides in `b7c36906c`; merged tree focused pass 61 `Ran 20 tests OK`, card suite `Ran 1358 tests OK (skipped=34)` (`captures/card-audit-pass61/focused-merged.log`, `captures/card-audit-pass61/card-suite-merged.log`).
- Count mirror: final `10049` Python tests on merged tree (origin `10029` + 20 pass 61 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on the Android phone (one real check is enough)

1. Open the cards page and fast double tap a card on the phone: exactly one detail card opens, never two and never zero.
2. On a narrow phone screen, look at the rank row and CLOSE button: ALL and all five rank buttons sit apart with no overlap, the labels are not cut off, and each button and CLOSE are easy to hit with a thumb.
3. Drag on the page to scroll, including starting on a card: the list scrolls and no card opens when the finger lifts.
4. Open the page while a talk prompt is open: the prompt closes cleanly, the page draws with no stuck prompt, and B works again after the page closes.
5. Confirm pass 59 first-find 25 Shards + 3 Glimmer once and repeat find zero, and earlier pass Play checks remain owed.
