# Card look pass 29 - card flow static finish across face, binder, detail, reveal and companion (TEST ONLY)

Pass 29 follows the closed pass 28 (`docs/CARD-AUDIT-PASS28.md`) on the floating-cards lane. Remote `main` moved during this task: another chat closed pass 28 at 22:08 UTC on 2026-12-18 before this side pushed, so pass 28 stayed closed and untouched and this side took the next free number, pass 29. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies on main `3972a373f`, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass29/round-01..20`, one `card look pass 29` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass29_pin.py`.

Style rules kept: no tween, no gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work.

## Round 01 - Ability rule cap left

- **Fault / gap:** The ability rule bold line under the card face started bare at the left with no cap.
- **Fix:** Add a static stone Ability rule cap left inside abilityRule at x 0, y -1, 2 x 4, stone 186,176,158 at 0.55, ZIndex 5. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round01.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Ability rule cap right

- **Fault / gap:** The ability rule bold line under the card face ended bare at the right with no cap.
- **Fix:** Add a static stone Ability rule cap right inside abilityRule at 2 px from the right, y -1, 2 x 4, stone 186,176,158 at 0.55, ZIndex 5. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round02.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Rank badge corner top left

- **Fault / gap:** The rank badge top rail began at x 1 y 1 while the left side began at y 3, leaving the top left corner open.
- **Fix:** Add a static FRAME_RIM Rank badge corner top left inside rankBadge at 1, 2, 1 x 1 at 0.6, ZIndex 6. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round03.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Rank badge corner top right

- **Fault / gap:** The rank badge top rail ended at x 13 y 1 while the right side began at y 3, leaving the top right corner open.
- **Fix:** Add a static FRAME_RIM Rank badge corner top right inside rankBadge at 12, 2, 1 x 1 at 0.6, ZIndex 6. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round04.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Rank badge corner bottom left

- **Fault / gap:** The rank badge left side stopped at y 11 while the foot rail sat at y 12, leaving the bottom left corner open.
- **Fix:** Add a static FRAME_RIM Rank badge corner bottom left inside rankBadge at 1, 11, 1 x 1 at 0.6, ZIndex 6. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round05.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Rank badge corner bottom right

- **Fault / gap:** The rank badge right side stopped at y 11 while the foot rail sat at y 12, leaving the bottom right corner open.
- **Fix:** Add a static FRAME_RIM Rank badge corner bottom right inside rankBadge at 12, 11, 1 x 1 at 0.6, ZIndex 6. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round06.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Binder band cap left

- **Fault / gap:** The binder band under the collection title started bare on the left with no end cap.
- **Fix:** Add a static stone Binder band cap left inside binderBand at the left end, 2 x 4, stone 186,176,158 at 0.55, ZIndex 31. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round07.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Binder band cap right

- **Fault / gap:** The binder band under the collection title started bare on the right with no end cap.
- **Fix:** Add a static stone Binder band cap right inside binderBand at the right end, 2 x 4, stone 186,176,158 at 0.55, ZIndex 31. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round08.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Detail top corner left

- **Fault / gap:** The detail panel top rule ended bare on the left with no corner cap.
- **Fix:** Add a static stone Detail top corner left inside detailTop at the left end, 1 x 3, stone 186,176,158 at 0.6, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round09.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Detail top corner right

- **Fault / gap:** The detail panel top rule ended bare on the right with no corner cap.
- **Fix:** Add a static stone Detail top corner right inside detailTop at the right end, 1 x 3, stone 186,176,158 at 0.6, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round10.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Detail foot band cap left

- **Fault / gap:** The detail panel foot band started bare on the left with no end cap.
- **Fix:** Add a static stone Detail foot band cap left inside detailFootBand at x 0, y -1, 1 x 4, stone 186,176,158 at 0.6, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round11.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal chip corner top left

- **Fault / gap:** The reveal chip top rail met the left side rail with an open left top corner gap.
- **Fix:** Add a static stone Reveal chip corner top left inside revealChip at the left top corner, 2 x 2, stone 186,176,158 at 0.7, ZIndex 40. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round12.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal chip corner top right

- **Fault / gap:** The reveal chip top rail met the right side rail with an open right top corner gap.
- **Fix:** Add a static stone Reveal chip corner top right inside revealChip at the right top corner, 2 x 2, stone 186,176,158 at 0.7, ZIndex 40. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round13.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Back shadow side rail left

- **Fault / gap:** The companion card back shadow had top and base rails but no left side rail.
- **Fix:** Add a static stone Back shadow side rail left inside backShadow at scale 0.08, 0.5, size 0.015 x 0.82, 110,103,92 at 0.85, ZIndex 0. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round14.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Back shadow side rail right

- **Fault / gap:** The companion card back shadow had top and base rails but no right side rail.
- **Fix:** Add a static stone Back shadow side rail right inside backShadow at scale 0.92, 0.5, size 0.015 x 0.82, 110,103,92 at 0.85, ZIndex 0. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round15.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Back spine foot

- **Fault / gap:** The companion card back spine line had a top cap but no foot cap.
- **Fix:** Add a static stone Back spine foot inside backSpine at scale 0.5, 0.96, size 1 x 0.03, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round16.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Detail title plate corner top left

- **Fault / gap:** The detail title plate top rail began at x 6 y 2 while the left rail began at y 3, leaving the top left corner open.
- **Fix:** Add a static stone Detail title plate corner top left inside detailTitlePlate at 0, 6, 1 x 1, stone 186,176,158 at 0.7, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round17.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Detail title plate corner top right

- **Fault / gap:** The detail title plate top rail ended at the right while the right rail began at y 3, leaving the top right corner open.
- **Fix:** Add a static stone Detail title plate corner top right inside detailTitlePlate at 1, -7, 1 x 1, stone 186,176,158 at 0.7, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round18.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Detail title plate corner bottom left

- **Fault / gap:** The detail title plate left rail stopped above the bottom rail, leaving the bottom left corner open.
- **Fix:** Add a static stone Detail title plate corner bottom left inside detailTitlePlate at 0, 6, 1 x 1, stone 186,176,158 at 0.7, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round19.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Detail title plate corner bottom right

- **Fault / gap:** The detail title plate right rail stopped above the bottom rail, leaving the bottom right corner open.
- **Fix:** Add a static stone Detail title plate corner bottom right inside detailTitlePlate at 1, -7, 1 x 1, stone 186,176,158 at 0.7, ZIndex 39. Fix commit `d1970476f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round20.py` failed first, then passed; focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 29 is closed on the repo side. 20 fresh rounds (all static finish rounds across the card flow) plus the pass 29 guard test in round 20 make 21 new tests; baseline all-20 plus guard failed first (`Ran 21 tests`, `FAILED (failures=21)`). Fix commit `d1970476f`; helper `scripts/test/card_pass29_pin.py`; 20 round tests under `scripts/test/test_card_pass29_round01..20.py`; 60 proof files under `captures/card-audit-pass29/round-01..20/` (40 SVG mockups and 20 `proof.md`); 20 hashed `card look pass 29` TEST ONLY ledger rows; Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md` with topic starting `claim holds;`. Pass 28 stayed closed and was not overwritten.
- **Checks:** focused pass 29 `Ran 21 tests OK`; focused pass 28 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4093 rows`); `queue_check.py` `QUEUE OK`; all three card BETA/map source pairs byte-identical.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; no movement work; card art untouched.

## Studio Play checklist owed on TahaLaptop (pass 28 and earlier kept, plus pass 29 additions)

Pass 28 checklist items 66-70 stay as written in `docs/CARD-AUDIT-PASS28.md`, pass 27 items 61-65 in `docs/CARD-AUDIT-PASS27.md`, and earlier passes in their docs. Pass 29 adds:

71. Card face at 320 px: Ability rule caps left/right (R1, R2) and Rank badge corners top/bottom left/right (R3-R6) sit quiet with no clipped text and no thick edge.
72. Binder and detail at 320 px: Binder band caps left/right (R7, R8), Detail top corners left/right (R9, R10), Detail foot band cap left (R11) and Detail title plate corners top/bottom left/right (R17-R20) close their rails with no overlap.
73. Reveal and companion at 320 px: Reveal chip top corners left/right (R12, R13), Back shadow side rails left/right (R14, R15) and Back spine foot (R16) sit quiet; companion card still hides with B and card art is untouched.
