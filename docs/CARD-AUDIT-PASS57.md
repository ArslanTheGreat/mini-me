# Card audit pass 57 - 20 fresh fail-first card reveal/hold, companion, cold-boot and find-report rounds (TEST ONLY)

Pass 57 follows card audit pass 56 (`0ee7be9ea`) and keeps earlier passes intact. Pass 57 started on `0ee7be9ea`; origin/main was fetched fresh at the start and was unchanged; fix/tests commit `714310680`; origin/main later advanced to `212481683` (pickaxe feel passes 94 and 95) and was merged keeping both sides in `09128312a`; final count mirror `9869`. 20 fresh fail-first rounds cover `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau` and `FindGround.luau`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Reveal queue preserved (rounds 01-04, 09).** `GirlCardsClient` kept one `pendingGirl` slot, so two reveals arriving in one frame overwrote the first; a duplicate reveal could not be deduped and a chip tap cleared the pending card even if its girl data was not loaded. Added `pendingAfter` FIFO, dedupe with `table.find`, chip tap promotion via `announceCard(nextId)`, one `syncRevealChip()` truth helper for cinema/page, and `playReveal` returns `true`/`false`; a failed start restores `pendingGirl`.
2. **Reveal hold flow locked (rounds 05-09).** `openPage` and `openDetail` could open under a visible reveal cinema or `HG_RevealCardOpen`. Both now refuse while cinema is visible; page open/close sync the chip so it cannot sit above the collection page at Z39; `playReveal` refuses to replace an already-open cinema and clear its token.
3. **Companion respawn and swap (rounds 10-13).** `CharacterRemoving` now clears `smoothed` and bumps `spawnToken`; `CharacterAdded` captures the token, clears `smoothed` before the 0.6 s wait, and returns if a newer spawn superseded it. `changedEvent` wraps the swap redraw in `pcall` and always calls `applyCardVisibility()` so a malformed payload cannot break card visibility.
4. **Cold-boot remotes (rounds 14-15).** `Cards.start` now parents `GirlCardRemotes` only after all five remotes (`State`, `SetParty`, `SetMode`, `Reveal`, `Changed`) exist, so a cold client cannot observe a partial folder. `waitForRemotes` checks `State`/`SetParty` are `RemoteFunction` and `Changed`/`Reveal` are `RemoteEvent` before returning the folder.
5. **Same-party swap no-op (round 16).** `Cards.setParty` now normalizes `s.party` and compares count/order after cleaning; an identical list returns `true` without push, save or print.
6. **FindTruth (rounds 17-18).** Missing plinths set `which = "part missing"` but did not increment `wrong`, so missing forms reported 0 disagree; now `wrong += 1`. The unreachable defensive guard in `report` moved to `Truth.start` with `type(mod) ~= "table" or type(mod.finds) ~= "function"`.
7. **FindGround (rounds 19-20).** After adding the seam ledge, the recheck used `{}` so its own new ledge always grounded it and the `"still nothing"` label was unreachable; it now probes with `{ folder }`. Removed the unreachable non-table `ignore` branch from `solidGroundAt`; every caller passes a table.

## Call coverage and owner notes

- All five changed BETA/map pairs are byte-identical with `cmp`: `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau`. `CardArt.luau` untouched.
- **Owner note 1 (still stands):** `GirlCompanions.luau` reads `HG_TalkOpen`, and no `SetAttribute("HG_TalkOpen", ...)` writer exists in this repo. Not written by this pass.
- **Owner note 2 (still stands):** read-only HUD find toast is 16 studs while server `MEET_RADIUS`/`FIND_RADIUS` is 14. Recommendation unchanged: keep server 14 authoritative and align HUD toast to 14; HUD files not edited.
- Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine, save, SAVE-LOCK and card style rules untouched.

## Checks

- Clean base `0ee7be9ea`: 20 pass 57 tests failed first, `Ran 20 tests FAILED (failures=20)` (`captures/card-audit-pass57/fail-first.log`).
- Focused pass 57 after fix: `Ran 20 tests OK` (`captures/card-audit-pass57/focused.log`).
- Card suite after fix: `Ran 1278 tests OK (skipped=34)` (`captures/card-audit-pass57/card-suite.log`).
- Count mirror: `9829` before origin merge (9809 base + 20 new tests); final `9869` on merged tree `09128312a` (origin `9849` + 20 pass 57 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- Merged tree `09128312a` (origin/main `212481683`): focused pass 57 `Ran 20 tests OK` (`captures/card-audit-pass57/focused-merged.log`), card suite `Ran 1278 tests OK (skipped=34)` (`captures/card-audit-pass57/card-suite-merged.log`).
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- Stale pin refreshed: `test_card_pass7_round05.py` for the guarded Changed redraw and visibility call.
- 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on TahaLaptop

1. Trigger two reveals close together (or a reveal while another is pending): confirm the second card stays queued, tapping the chip opens the first, and the next chip appears after the cinema ends; check chip tap with a slow-loaded card keeps the chip.
2. Open the collection page/detail near a find/reveal: confirm neither opens over the cinema, and the pending chip stays hidden under the page then returns on close.
3. Respawn in Play and swap a party card: confirm cards do not streak from the old body, stale respawn does not redraw twice, and swapping to a girl updates the shoulder cards/visibility; re-select the same party and confirm no extra save/log.
4. Cold boot in a fresh server: confirm all five GirlCardRemotes exist before the client logs remotes found, and cards work without a rejoin.
5. Read the FindTruth and FindGround report lines in a Play/test boot: missing plinth counts now count as disagree; seam line can say "still nothing" when no real floor is within reach. Pass 56 items 1-4 and pass 55 owed checks remain.
