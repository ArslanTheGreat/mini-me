# Card look pass 31 - card flow static finish plus companion card clear of the beam board at spawn (TEST ONLY)

Pass 31 follows the closed card look pass 30 (`docs/CARD-AUDIT-PASS30.md`) and pass 29 (`docs/CARD-AUDIT-PASS29.md`) on the floating-cards lane. Remote `main` moved during this task: another chat closed card look pass 30 before this side pushed, so pass 30 stayed closed and untouched and this side merged remote main `28557c6ce` and took the next free number, pass 31. Remote pass 30 also fixed the lead Mica Vale card offset at spawn; pass 31 keeps that lead offset and lowers the other two cards too so all three sit lower right and clear of the FOLLOW THE BEAMS board.

Style rules kept: no tween, no gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work.

## Round 01 - Ability plate rail left

- **Fault / gap:** The ability plate under the card art had dark fill but open side edges.
- **Fix:** Add static stone rails left and right inside abilityPlate at 0.02 and 0.96 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round01.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Ability plate rail right

- **Fault / gap:** The ability plate right edge was open under the card art.
- **Fix:** Add a static stone rail right inside abilityPlate at 0.96 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round02.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Stat plate rail left

- **Fault / gap:** The stat plate under the ability rule had open side edges on the left.
- **Fix:** Add a static stone Stat plate rail left inside statPlate at 0.02 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round03.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Stat plate rail right

- **Fault / gap:** The stat plate under the ability rule had open side edges on the right.
- **Fix:** Add a static stone Stat plate rail right inside statPlate at 0.96 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round04.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Page pill corner top left

- **Fault / gap:** The page ability pill top rail and left rail met with an open top left corner.
- **Fix:** Add a static stone Page pill corner top left inside pill at 0.05, 0.10, size 0.03 x 0.14, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round05.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page pill corner top right

- **Fault / gap:** The page ability pill top rail and right rail met with an open top right corner.
- **Fix:** Add a static stone Page pill corner top right inside pill at 0.92, 0.10, size 0.03 x 0.14, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round06.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page pill corner bottom left

- **Fault / gap:** The page ability pill base rail and left rail met with an open bottom left corner.
- **Fix:** Add a static stone Page pill corner bottom left inside pill at 0.05, 0.78, size 0.03 x 0.14, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round07.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page pill corner bottom right

- **Fault / gap:** The page ability pill base rail and right rail met with an open bottom right corner.
- **Fix:** Add a static stone Page pill corner bottom right inside pill at 0.92, 0.78, size 0.03 x 0.14, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round08.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Sentence plate rail left

- **Fault / gap:** The description sentence plate on the page had dark fill but open side edges on the left.
- **Fix:** Add a static stone Sentence plate rail left inside sentencePlate at 0.015 x, 0.12 to 0.88 y, stone 186,176,158 at 0.65, ZIndex 3. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round09.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Sentence plate rail right

- **Fault / gap:** The description sentence plate on the page had open side edges on the right.
- **Fix:** Add a static stone Sentence plate rail right inside sentencePlate at 0.973 x, 0.12 to 0.88 y, stone 186,176,158 at 0.65, ZIndex 3. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round10.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Binder rule cap left

- **Fault / gap:** The thin binder rule under the collection title started bare on the left with no end cap.
- **Fix:** Add a static stone Binder rule cap left inside binderRule at x 0, y -1, 1 x 3, stone 186,176,158 at 0.55, ZIndex 31. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round11.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Binder rule cap right

- **Fault / gap:** The thin binder rule under the collection title ended bare on the right with no end cap.
- **Fix:** Add a static stone Binder rule cap right inside binderRule at x 1, -1, y -1, 1 x 3, stone 186,176,158 at 0.55, ZIndex 31. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round12.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Mount corner top left

- **Fault / gap:** The binder card mount top rail and left side met with an open top left corner.
- **Fix:** Add a static stone Mount corner top left inside mount at x 1, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round13.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Mount corner top right

- **Fault / gap:** The binder card mount top rail and right side met with an open top right corner.
- **Fix:** Add a static stone Mount corner top right inside mount at x 1, -2, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round14.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail mount corner top left

- **Fault / gap:** The detail card mount top rail and left side met with an open top left corner.
- **Fix:** Add a static stone Detail mount corner top left inside detailMount at x 1, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 38. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round15.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Detail mount corner top right

- **Fault / gap:** The detail card mount top rail and right side met with an open top right corner.
- **Fix:** Add a static stone Detail mount corner top right inside detailMount at x 1, -2, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 38. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round16.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal chip corner bottom left

- **Fault / gap:** The reveal chip left side rail stopped above the bottom rail, leaving the bottom left corner open.
- **Fix:** Add a static stone Reveal chip corner bottom left inside revealChip at x 6, y 1, -10, 2 x 7, stone 186,176,158 at 0.7, ZIndex 40. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round17.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Reveal chip corner bottom right

- **Fault / gap:** The reveal chip right side rail stopped above the bottom rail, leaving the bottom right corner open.
- **Fix:** Add a static stone Reveal chip corner bottom right inside revealChip at x 1, -8, y 1, -10, 2 x 7, stone 186,176,158 at 0.7, ZIndex 40. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round18.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Back drop side rail left

- **Fault / gap:** The companion back drop corners and top/base rails left the left side open.
- **Fix:** Add a static stone Back drop side rail left inside backDrop at 0.066 x, 0.5 y, size 0.012 x 0.78, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round19.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Back drop side rail right

- **Fault / gap:** The companion back drop corners and top/base rails left the right side open.
- **Fix:** Add a static stone Back drop side rail right inside backDrop at 0.934 x, 0.5 y, size 0.012 x 0.78, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `dd19b2d67`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round20.py` failed first, then passed; failing first `Ran 22 tests FAILED (failures=22)`; focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Priority fix - Mica Vale companion card clear of FOLLOW THE BEAMS board at spawn

- **Fault:** At spawn the Mica Vale companion card at its old shoulder offsets covered the right side of the FOLLOW THE BEAMS board. This is in `GirlCompanions.luau`, a card/client file this lane owns. Remote pass 30 fixed the lead card; pass 31 keeps that fix and lowers the trailing cards too.
- **Fix:** Remote pass 30 already moved the lead Mica card to 5.6, 1.2, 4.4. Pass 31 keeps that lead offset and lowers the other two cards to 5.0, 0.7, 6.6 and 6.2, 0.5, 8.2 so all companion cards sit lower right and clear of the board; `cardsOn = true` and the B toggle stay; map copy matches. Fix commit `dd19b2d67`, renumber `9ca320ace`, merge `07ea24351`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass31/fix-companion-overlap/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_fix_companion_overlap.py` failed first, then passed; focused pass 31 `Ran 22 tests OK`.
- **Scope:** TEST ONLY, 0 Studio Play frames; real Studio Play proof on TahaLaptop owed.

## Close-out

- **Outcome:** pass 31 is closed on the repo side. 20 fresh static finish rounds plus the pass 31 guard test and the companion overlap fix make 22 new tests; baseline all failed first (`Ran 22 tests`, `FAILED (failures=22)`). Fix commit `dd19b2d67`, renumber `9ca320ace`, merge `07ea24351`; helper `scripts/test/card_pass31_pin.py`; 20 round tests `scripts/test/test_card_pass31_round01..20.py`; fix test `scripts/test/test_card_pass31_fix_companion_overlap.py`; proof under `captures/card-audit-pass31/` (40 SVG mockups and 20 `proof.md` for rounds plus 2 SVG mockups and 1 `proof.md` for the overlap fix, plus root logs); 21 hashed TEST ONLY ledger rows (20 `card look pass 31` plus 1 `card look pass 31` fix row); per-push Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md` with topic starting `claim holds;`. Pass 29 stayed closed and was not overwritten.
- **Checks:** focused pass 31 `Ran 22 tests OK`; focused card suite `Ran 761 tests OK (skipped=34)`; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4196 rows`); `queue_check.py` `QUEUE OK`; all three card BETA/map source pairs byte-identical with `cmp`.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; no movement work; no mine interior work; card art untouched.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 31 additions)

Pass 29 checklist items 71-73 stay as written in `docs/CARD-AUDIT-PASS29.md`, pass 28 items 66-70 in `docs/CARD-AUDIT-PASS28.md`, and earlier passes in their docs. Pass 31 adds:

74. Card face and page at 320 px: ability plate rails left/right (R1, R2), stat plate rails left/right (R3, R4), page pill corners top/bottom left/right (R5-R8) and sentence plate rails left/right (R9, R10) sit quiet with no clipped text.
75. Binder, detail and reveal at 320 px: binder rule caps left/right (R11, R12), mount corners top left/right (R13, R14), detail mount corners top left/right (R15, R16) and reveal chip corners bottom left/right (R17, R18) close their rails with no overlap.
76. Companion card at spawn: the Mica Vale card now sits lower right and does NOT cover the FOLLOW THE BEAMS board; B still hides the companion cards; back drop side rails left/right (R19, R20) sit quiet; card art untouched.
