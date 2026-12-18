# Card look pass 32 - card flow static finish across face, page, binder, detail, reveal and companion (TEST ONLY)

Pass 32 follows the closed pass 31 (`docs/CARD-AUDIT-PASS31.md`) on the floating-cards lane. Pass 32 was free on newest fetched `origin/main` `26d351549`; pass 31 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass32/round-01..20`, one `card look pass 32` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass32_pin.py`.

Style rules kept: no tween, no gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work.

## Round 01 - Frame top lip cap left

- **Fault / gap:** The card frame top lip started bare on the left with no end cap.
- **Fix:** Add a static stone Frame top lip cap left at 14, 3, 1 x 3, stone 186,176,158 at 0.5, ZIndex 2. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Frame top lip cap right

- **Fault / gap:** The card frame top lip ended bare on the right with no end cap.
- **Fix:** Add a static stone Frame top lip cap right at 81, 3, 1 x 3, stone 186,176,158 at 0.5, ZIndex 2. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Tier ink plate rail left

- **Fault / gap:** The tier ink plate on the rarity strip had dark fill but an open left edge.
- **Fix:** Add a static stone Tier ink plate rail left inside tierInkPlate at 0.02 x, 0.15 to 0.85 y, stone 186,176,158 at 0.65, ZIndex 6. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Tier ink plate rail right

- **Fault / gap:** The tier ink plate on the rarity strip had an open right edge.
- **Fix:** Add a static stone Tier ink plate rail right inside tierInkPlate at 0.96 x, 0.15 to 0.85 y, stone 186,176,158 at 0.65, ZIndex 6. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Page title core rail left

- **Fault / gap:** The page title core plate started bare on the left edge.
- **Fix:** Add a static stone Page title core rail left inside pageTitleCore at 0.008 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 3. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page title core rail right

- **Fault / gap:** The page title core plate ended bare on the right edge.
- **Fix:** Add a static stone Page title core rail right inside pageTitleCore at 0.98 x, 0.14 to 0.86 y, stone 186,176,158 at 0.65, ZIndex 3. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Description strap cap top

- **Fault / gap:** The description strap on the page had no top cap where it met the accent rule.
- **Fix:** Add a static stone Description strap cap top at 0.058, 0.333, size 0.034 x 0.014, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Description strap cap bottom

- **Fault / gap:** The description strap on the page had no bottom cap.
- **Fix:** Add a static stone Description strap cap bottom at 0.058, 0.706, size 0.034 x 0.014, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Edge mount lip cap left

- **Fault / gap:** The outgoing edge card mount lip started bare on the left.
- **Fix:** Add a static stone Edge mount lip cap left inside edgeMount at x 1, y 0, 1 x 2, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Edge mount lip cap right

- **Fault / gap:** The outgoing edge card mount lip ended bare on the right.
- **Fix:** Add a static stone Edge mount lip cap right inside edgeMount at x 1, -2, y 0, 1 x 2, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Detail top band cap left

- **Fault / gap:** The detail top band started bare on the left with no end cap.
- **Fix:** Add a static stone Detail top band cap left inside detailTopBand at x 0, y -1, 1 x 4, stone 186,176,158 at 0.55, ZIndex 39. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Detail top band cap right

- **Fault / gap:** The detail top band ended bare on the right with no end cap.
- **Fix:** Add a static stone Detail top band cap right inside detailTopBand at x 1, -1, y -1, 1 x 4, stone 186,176,158 at 0.55, ZIndex 39. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail mount rail cap left

- **Fault / gap:** The detail mount top rail started bare on the left.
- **Fix:** Add a static stone Detail mount rail cap left inside detailMount at x 8, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 38. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail mount rail cap right

- **Fault / gap:** The detail mount top rail ended bare on the right.
- **Fix:** Add a static stone Detail mount rail cap right inside detailMount at x 1, -10, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 38. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Mount corner bottom left

- **Fault / gap:** The binder card mount left side stopped at the bottom with an open bottom left corner.
- **Fix:** Add a static stone Mount corner bottom left inside mount at x 1, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Mount corner bottom right

- **Fault / gap:** The binder card mount right side stopped at the bottom with an open bottom right corner.
- **Fix:** Add a static stone Mount corner bottom right inside mount at x 1, -2, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Back medallion side rail left

- **Fault / gap:** The companion back medallion top and foot markers had no left side rail.
- **Fix:** Add a static stone Back medallion side rail left inside backMedallion at 0.36, 0.5, size 0.02 x 0.64, stone 186,176,158 at 0.55, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Back medallion side rail right

- **Fault / gap:** The companion back medallion top and foot markers had no right side rail.
- **Fix:** Add a static stone Back medallion side rail right inside backMedallion at 0.64, 0.5, size 0.02 x 0.64, stone 186,176,158 at 0.55, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Mount lip cap left

- **Fault / gap:** The binder card mount lip started bare on the left.
- **Fix:** Add a static stone Mount lip cap left inside mount at x 1, y 0, 1 x 2, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Mount lip cap right

- **Fault / gap:** The binder card mount lip ended bare on the right.
- **Fix:** Add a static stone Mount lip cap right inside mount at x 1, -2, y 0, 1 x 2, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `87f11b22a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass32/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 32 is closed on the repo side. 20 fresh static finish rounds plus the pass 32 guard test in round 20 make 21 new tests; baseline all 21 failed first (`Ran 21 tests`, `FAILED (failures=21)`). Fix commit `87f11b22a`; helper `scripts/test/card_pass32_pin.py`; 20 round tests `scripts/test/test_card_pass32_round01..20.py`; 60 proof files under `captures/card-audit-pass32/round-01..20/` (40 SVG mockups and 20 `proof.md`) plus root logs; 20 hashed `card look pass 32` TEST ONLY ledger rows; per-push Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md` with topic starting `claim holds;`. Pass 31 stayed closed and was not overwritten.
- **Checks:** focused pass 32 `Ran 21 tests OK`; focused card suite `Ran 782 tests OK (skipped=34)`; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4316 rows`); `queue_check.py` `QUEUE OK`; all three card BETA/map source pairs byte-identical with `cmp`.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; no movement work; no mine interior work; card art untouched.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 32 additions)

Pass 31 checklist items 74-76 in `docs/CARD-AUDIT-PASS31.md`, pass 30 items 74-78 in `docs/CARD-AUDIT-PASS30.md`, pass 29 items 71-73 in `docs/CARD-AUDIT-PASS29.md`, and earlier passes in their docs stay as written. Pass 32 adds:

79. Card face and page at 320 px: Frame top lip caps left/right (R1, R2), Tier ink plate rails left/right (R3, R4), Page title core rails left/right (R5, R6) and Description strap caps top/bottom (R7, R8) sit quiet with no clipped text.
80. Binder and detail at 320 px: Edge mount lip caps left/right (R9, R10), Detail top band caps left/right (R11, R12), Detail mount rail caps left/right (R13, R14), Mount corners bottom left/right (R15, R16) and Mount lip caps left/right (R19, R20) close their rails with no overlap.
81. Companion at 320 px: Back medallion side rails left/right (R17, R18) sit quiet; the companion card still hides with B and card art is untouched.
