# Card look pass 26 - card face, tap page, detail and reveal finish plus odd-data guard (TEST ONLY)

Pass 26 follows pass 25 (`docs/CARD-AUDIT-PASS25.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass26/`, adds one `card look pass 26` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 26 brief: finish quiet rank badge back corners, facts plate rails, bond track corners, page top corners, token plate corners, detail side and foot corners, detail title plate side rails and reveal chip side rail; then close an odd-data gap where a non-string name was measured by `getNameSize` instead of falling to the smallest size.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Rank badge back corner left

- **Fault / gap:** The rank badge back foot started at x 2 while the back edge sat at x 1, leaving the bottom left corner open.
- **Fix:** Add a static 1 x 1 stone Rank badge back corner left inside rankBadgeBack at x 1, y 15, FRAME_RIM at 0.55, ZIndex 4. Fix commit `50e54181c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round01.py` failed first, then passed; focused card suite `Ran 634 tests OK (skipped=34)`; count mirror 2 OK at 7404; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Rank badge back corner right

- **Fault / gap:** The rank badge back foot ended at x 16 while the back edge sat at x 17, leaving the bottom right corner open.
- **Fix:** Add a static 1 x 1 stone Rank badge back corner right inside rankBadgeBack at x 16, y 15, FRAME_RIM at 0.55, ZIndex 4. Fix commit `8de435fd9`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round02.py` failed first, then passed; focused card suite `Ran 635 tests OK (skipped=34)`; count mirror 2 OK at 7405; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Facts plate top rail

- **Fault / gap:** The facts plate on the tap page had no quiet top rail, so the facts text sat in a plain dark slab.
- **Fix:** Add a static Facts plate top rail inside factsPlate at scale 0.02, 0.06, size 0.96 x 0.04, TITLE_HIGHLIGHT_INK at 0.55, ZIndex 5. Fix commit `fec8a1631`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round03.py` failed first, then passed; focused card suite `Ran 636 tests OK (skipped=34)`; count mirror 2 OK at 7406; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Facts plate base rail

- **Fault / gap:** The facts plate on the tap page had no quiet base rail, so the facts slab ended without a stone foot.
- **Fix:** Add a static Facts plate base rail inside factsPlate at scale 0.02, 0.90, size 0.96 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `73b9166bb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round04.py` failed first, then passed; focused card suite `Ran 637 tests OK (skipped=34)`; count mirror 2 OK at 7407; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Bond track corner left

- **Fault / gap:** The bond track top rail ended at y 0.16 while the left side rail started at y 0.18, leaving the top left corner open.
- **Fix:** Add a static Bond track corner left inside bondTrack at scale 0.02, 0.16, size 0.02 x 0.02, FRAME_RIM at 0.6, ZIndex 4. Fix commit `96d11edfd`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round05.py` failed first, then passed; focused card suite `Ran 638 tests OK (skipped=34)`; count mirror 2 OK at 7408; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Bond track corner right

- **Fault / gap:** The bond track top rail ended at y 0.16 while the right side rail started at y 0.18, leaving the top right corner open.
- **Fix:** Add a static Bond track corner right inside bondTrack at scale 0.96, 0.16, size 0.02 x 0.02, FRAME_RIM at 0.6, ZIndex 4. Fix commit `49f031eaf`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round06.py` failed first, then passed; focused card suite `Ran 639 tests OK (skipped=34)`; count mirror 2 OK at 7409; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page top corner left

- **Fault / gap:** The page top lip ended at y 0.03 while the page top line started at y 0.034, leaving the upper left corner open.
- **Fix:** Add a static Page top corner left on page at scale 0.06, 0.030, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `05484c211`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round07.py` failed first, then passed; focused card suite `Ran 640 tests OK (skipped=34)`; count mirror 2 OK at 7410; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page top corner right

- **Fault / gap:** The page top lip ended at y 0.03 while the page top line started at y 0.034, leaving the upper right corner open.
- **Fix:** Add a static Page top corner right on page at scale 0.936, 0.030, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `fd314f8e5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round08.py` failed first, then passed; focused card suite `Ran 641 tests OK (skipped=34)`; count mirror 2 OK at 7411; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Token plate corner top left

- **Fault / gap:** The token plate top line started at x 3 while the left side line started at y 4, leaving the top left corner open.
- **Fix:** Add a static 1 x 1 stone Token plate corner top left inside tokenPlate at x 2, y 3, FRAME_RIM at 0.6, ZIndex 5. Fix commit `f06674132`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round09.py` failed first, then passed; focused card suite `Ran 642 tests OK (skipped=34)`; count mirror 2 OK at 7412; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Token plate corner top right

- **Fault / gap:** The token plate top line ended at x 11 while the right side line started at y 4, leaving the top right corner open.
- **Fix:** Add a static 1 x 1 stone Token plate corner top right inside tokenPlate at x 11, y 3, FRAME_RIM at 0.6, ZIndex 5. Fix commit `e48d4b952`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round10.py` failed first, then passed; focused card suite `Ran 643 tests OK (skipped=34)`; count mirror 2 OK at 7413; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Token plate corner bottom left

- **Fault / gap:** The token plate left side line ended at y 10 while the base line started at y 11, leaving the bottom left corner open.
- **Fix:** Add a static 1 x 1 stone Token plate corner bottom left inside tokenPlate at x 2, y 10, FRAME_RIM at 0.6, ZIndex 5. Fix commit `65ce00bd5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round11.py` failed first, then passed; focused card suite `Ran 644 tests OK (skipped=34)`; count mirror 2 OK at 7414; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Token plate corner bottom right

- **Fault / gap:** The token plate right side line ended at y 10 while the base line started at y 11, leaving the bottom right corner open.
- **Fix:** Add a static 1 x 1 stone Token plate corner bottom right inside tokenPlate at x 11, y 10, FRAME_RIM at 0.6, ZIndex 5. Fix commit `2d9538054`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round12.py` failed first, then passed; focused card suite `Ran 645 tests OK (skipped=34)`; count mirror 2 OK at 7415; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail side corner left

- **Fault / gap:** The detail side line started below the header rule with a four pixel gap, so the left side read open under the header.
- **Fix:** Add a static 1 x 4 stone Detail side corner left inside detailPanel at x 2, y DETAIL_HEADER_H, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `b9f34484f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round13.py` failed first, then passed; focused card suite `Ran 646 tests OK (skipped=34)`; count mirror 2 OK at 7416; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail side corner right

- **Fault / gap:** The detail side line started below the header rule with a four pixel gap, so the right side read open under the header.
- **Fix:** Add a static 1 x 4 stone Detail side corner right inside detailPanel at 3 px from the right, y DETAIL_HEADER_H, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `81f0f50a6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round14.py` failed first, then passed; focused card suite `Ran 647 tests OK (skipped=34)`; count mirror 2 OK at 7417; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail foot corner left

- **Fault / gap:** The detail foot band started at the inner pad while the side line sat at the panel edge, so the bottom left corner read open.
- **Fix:** Add a static 10 x 1 stone Detail foot corner left inside detailPanel at x 2, 9 px up from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `ca746333d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round15.py` failed first, then passed; focused card suite `Ran 648 tests OK (skipped=34)`; count mirror 2 OK at 7418; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Detail foot corner right

- **Fault / gap:** The detail foot band ended at the inner pad while the side line sat at the panel edge, so the bottom right corner read open.
- **Fix:** Add a static 10 x 1 stone Detail foot corner right inside detailPanel at 12 px from the right, 9 px up from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `5aa7134b2`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round16.py` failed first, then passed; focused card suite `Ran 649 tests OK (skipped=34)`; count mirror 2 OK at 7419; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Detail title plate rail left

- **Fault / gap:** The detail title plate had top and bottom inner rails but no left side rail, so the title field read open inside the header.
- **Fix:** Add a static Detail title plate rail left inside detailTitlePlate at x 6, y 3, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `d99964992`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round17.py` failed first, then passed; focused card suite `Ran 650 tests OK (skipped=34)`; count mirror 2 OK at 7420; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Detail title plate rail right

- **Fault / gap:** The detail title plate had top and bottom inner rails but no right side rail, so the title field read open inside the header.
- **Fix:** Add a static Detail title plate rail right inside detailTitlePlate at 7 px from the right, y 3, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `4336846ff`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round18.py` failed first, then passed; focused card suite `Ran 651 tests OK (skipped=34)`; count mirror 2 OK at 7421; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Reveal chip side rail left

- **Fault / gap:** The reveal chip had top and bottom inner rails but no left side rail, so the chip face read open at its left edge.
- **Fix:** Add a static Reveal chip side rail left inside revealChip at 6 px from the left, 10 px down, size 1 x height - 20, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `de861468b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round19.py` failed first, then passed; focused card suite `Ran 652 tests OK (skipped=34)`; count mirror 2 OK at 7422; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Name size non-string guard

- **Fault / gap:** getNameSize turned a non-string name into text with tostring and measured it, so a boolean or table name could pick a larger name size instead of the 13 px fallback.
- **Fix:** Before the name is cleaned, return CardArt.NAME_MIN when name is not a string, so only real string names are measured. Fix commit `8cd13213b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass26/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass26_round20.py` failed first, then passed; focused card suite `Ran 654 tests OK (skipped=34)`; count mirror 2 OK at 7424; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

