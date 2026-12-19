# Card audit pass 41 - 20 fresh fail-first guard rounds for the new card lane (TEST ONLY)

Pass 41 follows origin card redesign pass 41 (`docs/CARD-REDESIGN.md`) and card look passes 31-38, all kept untouched. Main was pulled first to `8016e6f4e` (the requested floor was `8016e6f4e` or newer) and includes the card redesign 2 work at `e60d7cbd1`.

Twenty fresh guard rounds were added in the card lane only: `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and the `GirlCards.luau` server. They cover the new layout and state: offset and overlap math with 1 to 3 party cards, hide rules (reveal, cinema, Deep Well reveal, edge panel, B toggle), tap open/close with bad or missing girl data, server `setParty` and `persist` calls with nil or bad player, collection grid sizes at 320 and 1920, and detail panel scrolling.

Every round test failed first: `Ran 21 tests ... FAILED (failures=22)` across all 20 rounds (`captures/card-audit-pass41/fail-first.log`, copy `fail-first.txt`). After the fixes: `Ran 21 tests ... OK` (`round-tests.log`). Full card suite: `Ran 958 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass41/round-01..20/` with `checks.log`, `evidence.json` and `report.md`. Fix/tests commit `3bded38e0`. Twenty `card audit pass 41` TEST ONLY ledger rows.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, no movement edits, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`), no other lane file touched, no mine/mine seam/mine lighting/mine mouth/seam colour files touched, no save and no publish, card art left alone. All rounds are TEST ONLY, 0 Studio Play frames. Keep BETA and map copies byte-identical: all four card pairs now match with `cmp`.

## What changed

- **Offsets and 1-3 party cards (R01-R03):** `GirlCompanions` adds `MAX_CARDS = 3`, `offsetFor(index)` with a finite fallback and clamped 1..3 range, dedupes and caps `partyKey()`, and rebuilds cards with contiguous slots. The 1-3 card projection model at 1280 x 720 and 1920 x 863, depth 20/35, with the maximum 1.2% breathe scale, has no overlap and stays inside margins.
- **Hide rules (R04-R07):** `overlayOpen()` now hides cards for truthy non-string `EdgeMenu` values, truthy reveal-card attribute values (`1` and `"true"`), a visible `GuiObject` parent as well as `ScreenGui`, and a missing `PlayerGui` (hide until UI is ready). Existing reveal card, cinema (`GirlCards.Reveal`), Deep Well reveal and `cardsOn = true` / B toggle rules stay.
- **Tap open/close with bad or missing data (R08-R12):** blank and control-character string ids are rejected by `openDetail`; invalid targets clear any stale detail card and page; `closePage` hides an open detail and clears `detailGirlId`; collection card taps and R party rotation wrap `PartyFn:InvokeServer` in `pcall` and restore the previous state on error or bad reply.
- **Detail scroll (R13-R15):** `detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y`; `layoutDetail` clamps `CanvasPosition` to the new content range on resize; refreshing the same open detail keeps its scroll position while opening a different card resets to top.
- **Card layout data (R16):** `CardArt.HERO_STAT_W = 108`; `statText` measures against the 108 px hero stat row instead of the old 76 px text box.
- **Collection grid (R17):** grid width now subtracts the 6 px scroll padding from `scroll.AbsoluteSize.X`. Measured cell sizes: 320 = 2 columns x 142 px (290 px row), 1024 = 5 x 194, 1280 = 7 x 173, 1920 = 8 x 220; no row overruns content width.
- **Server and parity (R18-R20):** BETA `GirlCards.luau` is synced with the map copy, so both are byte-identical and gain the map copy's earlier guards (finite bond delta, persist on bond/meet/mode, unknown-girl mode guard, find cleanup, map place guard). Both now reject nil or non-Player values in `Cards.setParty` (`false, "No player."`) before reading state, and `persist(player)` validates the player and returns true/false instead of throwing or returning nil.

## Rounds 01-20

## Round 01 - Offset fallback and 1-3 card overlap

- **Fault / gap:** Offset index and non-finite index had no guarded helper; a bad index could fall through or lose the finite fallback.
- **Fix:** Add `MAX_CARDS = 3` and `offsetFor(index)` in `GirlCompanions.luau`; use it in the trail loop. Fix commit `3bded38e0`.
- **Test:** `scripts/test/test_card_audit_pass41_round01.py` failed first, then passed; 1-3 card overlap model with max breathe passes.
- **Proof:** `captures/card-audit-pass41/round-01/` (TEST ONLY, 0 Studio Play frames).

## Round 02 - Party key dedupe and cap

- **Fault / gap:** A bad state party with duplicates or more than three ids could produce duplicate cards at the same offsets.
- **Fix:** `partyKey()` uses a seen set and caps parts at `MAX_CARDS`.
- **Test:** `scripts/test/test_card_audit_pass41_round02.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-02/`.

## Round 03 - Contiguous card slots

- **Fault / gap:** Rebuilding cards used the party index as the slot, so a missing or bad party entry left a gap in card slots and smoothed keys.
- **Fix:** `rebuildCards()` counts built cards and uses `local slot = #cards + 1` up to `MAX_CARDS`.
- **Test:** `scripts/test/test_card_audit_pass41_round03.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-03/`.

## Round 04 - Truthy non-string EdgeMenu hides cards

- **Fault / gap:** `EdgeMenu` was only checked as a non-empty string; boolean true or a number left floating cards visible over an open edge panel.
- **Fix:** Keep the string check and add `edge == true` or a finite non-zero number check in `overlayOpen()`.
- **Test:** `scripts/test/test_card_audit_pass41_round04.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-04/`.

## Round 05 - Truthy reveal-card attribute hides cards

- **Fault / gap:** `HG_RevealCardOpen` was only checked with `== true`; `1` or `"true"` did not hide floating cards.
- **Fix:** Add a `revealCard` check for `1` and `"true"` after the existing `== true` check.
- **Test:** `scripts/test/test_card_audit_pass41_round05.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-05/`.

## Round 06 - shown accepts visible GuiObject parent

- **Fault / gap:** `shown()` only accepted a `ScreenGui` parent, so a reveal wrapped in a visible `GuiObject` was missed.
- **Fix:** Compute `parentOk` for ScreenGui enabled or visible GuiObject parent; keep child visible and GuiObject checks.
- **Test:** `scripts/test/test_card_audit_pass41_round06.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-06/`.

## Round 07 - Hide while PlayerGui is missing; keep all overlay rules

- **Fault / gap:** When `PlayerGui` was missing, `overlayOpen()` returned false and floating cards could show during join or teardown.
- **Fix:** Return true while `PlayerGui` is missing, so cards stay hidden until UI is ready; reveal, cinema, Deep Well, `cardsOn = true` and B toggle stay unchanged.
- **Test:** `scripts/test/test_card_audit_pass41_round07.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-07/`.

## Round 08 - Reject blank or control-character detail ids

- **Fault / gap:** A table target with an empty, whitespace-only or control-character string id passed the type check and opened a detail card with bad data.
- **Fix:** After the existing `idOk` type check, set `idOk = false` for blank or control-character string ids.
- **Test:** `scripts/test/test_card_audit_pass41_round08.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-08/`.

## Round 09 - Invalid detail target clears stale content

- **Fault / gap:** An invalid detail target hid the detail panel but left the previous card and page children in place.
- **Fix:** Both invalid-target branches clear `detailCard` and `detailPage` children before returning.
- **Test:** `scripts/test/test_card_audit_pass41_round09.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-09/`.

## Round 10 - closePage clears an open detail

- **Fault / gap:** `closePage()` hid the collection page but left an open detail visible/id set if called directly.
- **Fix:** `closePage` hides `detail` and sets `detailGirlId = nil` before clearing the EdgeMenu attribute.
- **Test:** `scripts/test/test_card_audit_pass41_round10.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-10/`.

## Round 11 - Collection card tap guards PartyFn errors

- **Fault / gap:** A throwing `PartyFn:InvokeServer` in a collection card tap skipped recovery and never opened detail.
- **Fix:** Wrap the call in `pcall`, restore `previousState` when it fails, and keep the existing non-table guard; detail still opens for a valid girl.
- **Test:** `scripts/test/test_card_audit_pass41_round11.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-11/`.

## Round 12 - R party rotation guards PartyFn errors

- **Fault / gap:** R rotation called `PartyFn:InvokeServer` without a pcall; an error could break the input handler and state.
- **Fix:** Use the same pcall + previous-state restore guard in the R handler.
- **Test:** `scripts/test/test_card_audit_pass41_round12.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-12/`.

## Round 13 - Detail scroll runs on the vertical axis

- **Fault / gap:** `detailScroll` did not set `ScrollingDirection`, so horizontal drift was possible on touch.
- **Fix:** Set `detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y`.
- **Test:** `scripts/test/test_card_audit_pass41_round13.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-13/`.

## Round 14 - Detail scroll clamps CanvasPosition on layout

- **Fault / gap:** Resizing the panel left an old `CanvasPosition` that could exceed the new content range.
- **Fix:** Compute `maxScroll` in `layoutDetail` and clamp a sanitized `scrollY` into `0..maxScroll`.
- **Test:** `scripts/test/test_card_audit_pass41_round14.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-14/`.

## Round 15 - Refresh keeps the same open detail scroll position

- **Fault / gap:** `refreshAllNow` reopened the detail and reset scroll to zero even when the same girl stayed open.
- **Fix:** Capture `sameGirl` before assigning `detailGirlId` and reset to zero only when it is not the same open detail.
- **Test:** `scripts/test/test_card_audit_pass41_round15.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-15/`.

## Round 16 - Stat line measured against the 108 px hero row

- **Fault / gap:** `statText` measured against the old 76 px text box, so the new 108 px hero stat row shortened a line that fits.
- **Fix:** Add `CardArt.HERO_STAT_W = 108` and measure against `statW = CardArt.HERO_STAT_W or CardArt.STAT.w`.
- **Test:** `scripts/test/test_card_audit_pass41_round16.py` failed first, then passed; old stat pins updated to the new width.
- **Proof:** `captures/card-audit-pass41/round-16/`.

## Round 17 - Collection grid subtracts scroll padding

- **Fault / gap:** `gridW` used the full scroll width, so 6 px of padding made 320 and wide rows overrun the content width.
- **Fix:** Clamp `gridW` to `scroll.AbsoluteSize.X - 6` when the scroll is wider than 6 px; measured sizes 320 = 2 x 142, 1024 = 5 x 194, 1280 = 7 x 173, 1920 = 8 x 220.
- **Test:** `scripts/test/test_card_audit_pass41_round17.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-17/`.

## Round 18 - All four card-lane BETA and map pairs match

- **Fault / gap:** `Server/GirlCards.luau` map copy and BETA copy differed, so BETA missed map's bond delta, persist and mode guards.
- **Fix:** Sync BETA `GirlCards.luau` from the map copy and copy back; all four card pairs are byte-identical.
- **Test:** `scripts/test/test_card_audit_pass41_round18.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-18/`.

## Round 19 - Server setParty rejects nil or bad player

- **Fault / gap:** `Cards.setParty(player, list)` called `of(player)` before checking the player, so nil or a non-Player value could throw.
- **Fix:** Add a `typeof(player) ~= "Instance" or not player:IsA("Player")` guard returning `false, "No player."` before `of(player)`.
- **Test:** `scripts/test/test_card_audit_pass41_round19.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass41/round-19/`.

## Round 20 - Server persist validates player and reports success

- **Fault / gap:** `persist(player)` called `saved(player)` with no player guard and returned nil even when a save happened.
- **Fix:** Validate player at the top, return false for bad player or missing Save, return true after `Save.push` and `Save.save`.
- **Test:** `scripts/test/test_card_audit_pass41_round20.py` failed first, then passed; the earlier persist pin in `test_card_redesign_2.py` still passes.
- **Proof:** `captures/card-audit-pass41/round-20/`.

## Close-out

- **Files:** `CardArt.luau` (R16); `GirlCardsClient.luau` (R08-R15, R17); `GirlCompanions.luau` (R01-R07); `GirlCards.luau` server (R18-R20), with all four BETA and map copies byte-identical.
- **Tests:** new `scripts/test/card_audit_pass41_pin.py` and `test_card_audit_pass41_round01..20.py` (21 tests); six old card-lane pins updated for the new guarded bodies (`test_card_pass2_round07`, `pass3_round17`, `pass7_round06`, `pass8_round12`, `pass11_round13`, `pass19_round14`). Origin card redesign pass 41, card look passes 31-38 and all other card tests stay intact.
- **Proof:** `captures/card-audit-pass41/` with `fail-first.log`, `fail-first.txt`, `round-tests.log`, `card-suite.log`, `proof.md`, and `round-01..20/` (`checks.log`, `evidence.json`, `report.md`); 65 proof files.
- **Origin merge:** origin/main moved during close-out to `428377bb5` (NPC pass 41 and 42 close-outs, count 8578); merged keeping both sides in `0a3ea3c4d`, origin NPC entries stay intact; final merged tree count mirror 8599.
- **Checks:** failing first `Ran 21 tests in 0.012s FAILED (failures=22)` (all 20 rounds fail); focused pass 41 `Ran 21 tests in 0.003s OK`; card suite `Ran 958 tests OK (skipped=34)` on the merged tree; count mirror 8599 (2 OK); board/heading tests 13 OK; `queue_check.py` `QUEUE OK`; `proof_ledger.py --check` clean; `maintain.py --check --tests 8599` consistent; all four `cmp` checks match. Cloud tests only.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` and `Tools.luau` untouched; R6 only, no R15, joint C0 only, no Right Shoulder.Transform; movement and mine untouched.

## Studio Play checklist owed (Master / TahaLaptop)

Earlier card redesign and card look checklists stay as written in their docs. Pass 41 adds:

- [ ] 101. With 1, 2 and 3 party cards at spawn and near the Lost Meridian portal, the floating cards do not overlap each other, stay clear of the FOLLOW THE BEAMS board, Lost Meridian portal and HUD, and use the pass 41 offsets.
- [ ] 102. Overlay hide rules: reveal card, cinema, Deep Well reveal and an open edge panel hide all floating cards; B hides/shows them and stays off/on correctly after an overlay closes.
- [ ] 103. Tap met cards with good and bad/missing data: a valid tap opens the right detail, invalid data never leaves stale card/page content, closing the page hides the detail, and a server failure does not break the card or R rotation.
- [ ] 104. Detail panel scrolls vertically; scrolling down a detail and triggering a state refresh keeps the position for the same girl, opening a different girl resets to top, and resizing clamps the position.
- [ ] 105. Collection grid at 320 px shows 2 x 142 px cards with the row inside the scroll width; at 1920 px shows 8 x 220 px cards with no row overrun; stat line reads in full on the 108 px hero row.
- [ ] 106. Server setParty/persist with valid players saves the party; no nil or bad-player error in Output. BETA and map copies are identical.
