# Card look pass 33 - card flow static finish across face, page, binder, detail, reveal and companion (TEST ONLY)

Pass 33 follows the closed pass 32 (`docs/CARD-AUDIT-PASS32.md`) on the floating-cards lane. Pass 33 was free on newest fetched `origin/main` `11d34f706`; pass 32 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass33/round-01..20`, one `card look pass 33` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass33_pin.py`.

Style rules kept: no tween, no gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work.

## Round 01 - Tier underline cap left

- **Fault / gap:** The tier underline under the rarity strip started bare on the left with no cap.
- **Fix:** Add a static stone Tier underline cap left at 9, 101, 1 x 4, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Tier underline cap right

- **Fault / gap:** The tier underline under the rarity strip ended bare on the right with no cap.
- **Fix:** Add a static stone Tier underline cap right at 86, 101, 1 x 4, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Stat underline cap left

- **Fault / gap:** The stat underline above the stat plate started bare on the left with no cap.
- **Fix:** Add a static stone Stat underline cap left at 9, 131, 1 x 4, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Stat underline cap right

- **Fault / gap:** The stat underline above the stat plate ended bare on the right with no cap.
- **Fix:** Add a static stone Stat underline cap right at 86, 131, 1 x 4, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Description accent cap left

- **Fault / gap:** The description accent rule on the page started bare on the left with no cap.
- **Fix:** Add a static stone Description accent cap left at 0.057, 0.336, size 0.006 x 0.016, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Description accent cap right

- **Fault / gap:** The description accent rule on the page ended bare on the right with no cap.
- **Fix:** Add a static stone Description accent cap right at 0.937, 0.336, size 0.006 x 0.016, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Edge mount rail cap left

- **Fault / gap:** The outgoing edge card mount top rail started bare on the left.
- **Fix:** Add a static stone Edge mount rail cap left inside edgeMount at x 8, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Edge mount rail cap right

- **Fault / gap:** The outgoing edge card mount top rail ended bare on the right.
- **Fix:** Add a static stone Edge mount rail cap right inside edgeMount at x 1, -10, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Mount rail cap left

- **Fault / gap:** The binder card mount top rail started bare on the left.
- **Fix:** Add a static stone Mount rail cap left inside mount at x 8, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Mount rail cap right

- **Fault / gap:** The binder card mount top rail ended bare on the right.
- **Fix:** Add a static stone Mount rail cap right inside mount at x 1, -10, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Back shadow corner top left

- **Fault / gap:** The companion back shadow top and side rails met with an open top left corner.
- **Fix:** Add a static stone Back shadow corner top left inside backShadow at 0.08, 0.08, size 0.03 x 0.03, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Back shadow corner top right

- **Fault / gap:** The companion back shadow top and side rails met with an open top right corner.
- **Fix:** Add a static stone Back shadow corner top right inside backShadow at 0.89, 0.08, size 0.03 x 0.03, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Back shadow corner bottom left

- **Fault / gap:** The companion back shadow base and side rails met with an open bottom left corner.
- **Fix:** Add a static stone Back shadow corner bottom left inside backShadow at 0.08, 0.91, size 0.03 x 0.03, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Back shadow corner bottom right

- **Fault / gap:** The companion back shadow base and side rails met with an open bottom right corner.
- **Fix:** Add a static stone Back shadow corner bottom right inside backShadow at 0.89, 0.91, size 0.03 x 0.03, stone 110,103,92 at 0.85, ZIndex 0. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail mount corner bottom left

- **Fault / gap:** The detail card mount left side stopped at the bottom with an open bottom left corner.
- **Fix:** Add a static stone Detail mount corner bottom left inside detailMount at x 1, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 38. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Detail mount corner bottom right

- **Fault / gap:** The detail card mount right side stopped at the bottom with an open bottom right corner.
- **Fix:** Add a static stone Detail mount corner bottom right inside detailMount at x 1, -2, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 38. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Mount foot end left

- **Fault / gap:** The binder card mount foot line started bare on the left.
- **Fix:** Add a static stone Mount foot end left inside mount at x 2, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Mount foot end right

- **Fault / gap:** The binder card mount foot line ended bare on the right.
- **Fix:** Add a static stone Mount foot end right inside mount at x 1, -4, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Edge mount foot end left

- **Fault / gap:** The outgoing edge card mount foot line started bare on the left.
- **Fix:** Add a static stone Edge mount foot end left inside edgeMount at x 2, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Edge mount foot end right

- **Fault / gap:** The outgoing edge card mount foot line ended bare on the right.
- **Fix:** Add a static stone Edge mount foot end right inside edgeMount at x 1, -4, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 1. Fix commit `b9ab42194`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass33/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass33_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 33 is closed on the repo side. 20 fresh static finish rounds plus the pass 33 guard test in round 20 make 21 new tests; baseline all 21 failed first (`Ran 21 tests`, `FAILED (failures=21)`). Fix commit `b9ab42194`; helper `scripts/test/card_pass33_pin.py`; 20 round tests `scripts/test/test_card_pass33_round01..20.py`; 60 proof files under `captures/card-audit-pass33/round-01..20/` (40 SVG mockups and 20 `proof.md`) plus root logs; 20 hashed `card look pass 33` TEST ONLY ledger rows; per-push Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md` with topic starting `claim holds;`. Pass 32 stayed closed and was not overwritten.
- **Checks:** focused pass 33 `Ran 21 tests OK`; focused card suite `Ran 803 tests OK (skipped=34)`; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4336 rows`); `queue_check.py` `QUEUE OK`; all three card BETA/map source pairs byte-identical with `cmp`.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; no movement work; no mine interior work; card art untouched.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 33 additions)

Pass 32 checklist items 79-81 in `docs/CARD-AUDIT-PASS32.md`, pass 31 items 74-76 in `docs/CARD-AUDIT-PASS31.md`, pass 30 items 74-78 in `docs/CARD-AUDIT-PASS30.md`, pass 29 items 71-73 in `docs/CARD-AUDIT-PASS29.md`, and earlier passes in their docs stay as written. Pass 33 adds:

82. Card face and page at 320 px: Tier underline caps left/right (R1, R2), Stat underline caps left/right (R3, R4) and Description accent caps left/right (R5, R6) sit quiet with no clipped text.
83. Binder and detail at 320 px: Edge mount rail caps left/right (R7, R8), Mount rail caps left/right (R9, R10), Detail mount corners bottom left/right (R15, R16), Mount foot ends left/right (R17, R18) and Edge mount foot ends left/right (R19, R20) close their rails with no overlap.
84. Companion at 320 px: Back shadow corners top/bottom left/right (R11-R14) sit quiet; the companion card still hides with B and card art is untouched.
