# Card look pass 27 - card face, tap page, detail and reveal finish plus odd-data guard (TEST ONLY)

Pass 27 follows pass 26 (`docs/CARD-AUDIT-PASS26.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass27/`, adds one `card look pass 27` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 27 brief: finish quiet facts plate side rails, heritage plate side rails, bond line plate side rails, page pill side rails, page rank corners, page stat bottom corners, reveal chip right side rail and detail rule caps; then close an odd-data gap where a control-only fallback chip id was checked before control cleanup and left no visible chip name.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Facts plate rail left

- **Fault / gap:** The facts plate had top and base rails but no left side rail, so the inner frame read open on the left.
- **Fix:** Add a static Facts plate rail left inside factsPlate at scale 0.02, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `0b122d8dc`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round01.py` failed first, then passed; focused card suite `Ran 655 tests OK (skipped=34)`; count mirror 2 OK at 7460; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Facts plate rail right

- **Fault / gap:** The facts plate had top and base rails but no right side rail, so the inner frame read open on the right.
- **Fix:** Add a static Facts plate rail right inside factsPlate at scale 0.96, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `7cb9e5417`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round02.py` failed first, then passed; focused card suite `Ran 656 tests OK (skipped=34)`; count mirror 2 OK at 7461; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Heritage plate rail left

- **Fault / gap:** The heritage plate had top and base rails but no left side rail, so its inner frame read open on the left.
- **Fix:** Add a static Heritage plate rail left inside heritagePlate at scale 0.02, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `a8eb9084f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round03.py` failed first, then passed; focused card suite `Ran 657 tests OK (skipped=34)`; count mirror 2 OK at 7462; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Heritage plate rail right

- **Fault / gap:** The heritage plate had top and base rails but no right side rail, so its inner frame read open on the right.
- **Fix:** Add a static Heritage plate rail right inside heritagePlate at scale 0.96, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `605ee8d63`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round04.py` failed first, then passed; focused card suite `Ran 658 tests OK (skipped=34)`; count mirror 2 OK at 7463; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Page pill rail left

- **Fault / gap:** The ability pill had top and base inner rails but no left side rail, so the pill face read open inside its stroke.
- **Fix:** Add a static Page pill rail left inside pill at scale 0.05, 0.22, size 0.02 x 0.58, FRAME_RIM at 0.65, ZIndex 4. Fix commit `7c5f51209`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round05.py` failed first, then passed; focused card suite `Ran 659 tests OK (skipped=34)`; count mirror 2 OK at 7464; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page pill rail right

- **Fault / gap:** The ability pill had top and base inner rails but no right side rail, so the pill face read open inside its stroke.
- **Fix:** Add a static Page pill rail right inside pill at scale 0.93, 0.22, size 0.02 x 0.58, FRAME_RIM at 0.65, ZIndex 4. Fix commit `11ca9e3a0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round06.py` failed first, then passed; focused card suite `Ran 660 tests OK (skipped=34)`; count mirror 2 OK at 7465; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page rank corner top left

- **Fault / gap:** The page rank badge top rail started at x 0.08 while the left side started at y 0.20, leaving the top left corner open.
- **Fix:** Add a static Page rank corner top left inside pageRank at scale 0.04, 0.08, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `c398322d7`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round07.py` failed first, then passed; focused card suite `Ran 661 tests OK (skipped=34)`; count mirror 2 OK at 7466; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page rank corner top right

- **Fault / gap:** The page rank badge top rail ended at x 0.92 while the right side started at y 0.20, leaving the top right corner open.
- **Fix:** Add a static Page rank corner top right inside pageRank at scale 0.92, 0.08, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `02d059a88`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round08.py` failed first, then passed; focused card suite `Ran 662 tests OK (skipped=34)`; count mirror 2 OK at 7467; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Page rank corner bottom left

- **Fault / gap:** The page rank badge left side ended at y 0.80 while the foot rail sat at y 0.80 to 0.92, leaving the bottom left corner open.
- **Fix:** Add a static Page rank corner bottom left inside pageRank at scale 0.04, 0.80, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `4b2f49269`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round09.py` failed first, then passed; focused card suite `Ran 663 tests OK (skipped=34)`; count mirror 2 OK at 7468; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Page rank corner bottom right

- **Fault / gap:** The page rank badge right side ended at y 0.80 while the foot rail sat at y 0.80 to 0.92, leaving the bottom right corner open.
- **Fix:** Add a static Page rank corner bottom right inside pageRank at scale 0.92, 0.80, size 0.04 x 0.12, FRAME_RIM at 0.6, ZIndex 6. Fix commit `0bb19f9f4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round10.py` failed first, then passed; focused card suite `Ran 664 tests OK (skipped=34)`; count mirror 2 OK at 7469; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Page stat corner bottom left

- **Fault / gap:** The page stat strip left side stopped at y 0.76 while the lip and foot sat lower, leaving the bottom left corner open.
- **Fix:** Add a static Page stat corner bottom left inside statStrip at scale 0.04, 0.76, size 0.015 x 0.10, FRAME_RIM at 0.6, ZIndex 2. Fix commit `6be57be06`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round11.py` failed first, then passed; focused card suite `Ran 665 tests OK (skipped=34)`; count mirror 2 OK at 7470; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Page stat corner bottom right

- **Fault / gap:** The page stat strip right side stopped at y 0.76 while the lip and foot sat lower, leaving the bottom right corner open.
- **Fix:** Add a static Page stat corner bottom right inside statStrip at scale 0.965, 0.76, size 0.015 x 0.10, FRAME_RIM at 0.7, ZIndex 2. Fix commit `60a20a03f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round12.py` failed first, then passed; focused card suite `Ran 666 tests OK (skipped=34)`; count mirror 2 OK at 7471; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Bond line plate rail left

- **Fault / gap:** The bond line plate had no quiet left side rail, so the level and bond text plate read open on the left.
- **Fix:** Add a static Bond line plate rail left inside bondLinePlate at scale 0.02, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `dd40b6693`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round13.py` failed first, then passed; focused card suite `Ran 667 tests OK (skipped=34)`; count mirror 2 OK at 7472; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Bond line plate rail right

- **Fault / gap:** The bond line plate had no quiet right side rail, so the level and bond text plate read open on the right.
- **Fix:** Add a static Bond line plate rail right inside bondLinePlate at scale 0.96, 0.14, size 0.02 x 0.72, FRAME_RIM at 0.6, ZIndex 5. Fix commit `5fcfa51d8`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round14.py` failed first, then passed; focused card suite `Ran 668 tests OK (skipped=34)`; count mirror 2 OK at 7473; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail rule cap left

- **Fault / gap:** The detail header rule started at the inner pad with no left cap, so its end read open under the header.
- **Fix:** Add a static 3 x 3 stone Detail rule cap left inside detailRule at x 0, y -1, Color3.fromRGB(186, 176, 158) at 0.55, ZIndex 39. Fix commit `d0bda9fc1`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round15.py` failed first, then passed; focused card suite `Ran 669 tests OK (skipped=34)`; count mirror 2 OK at 7474; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Detail rule cap right

- **Fault / gap:** The detail header rule ended at the inner pad with no right cap, so its end read open under the header.
- **Fix:** Add a static 3 x 3 stone Detail rule cap right inside detailRule at 3 px from the right, y -1, Color3.fromRGB(186, 176, 158) at 0.55, ZIndex 39. Fix commit `3430dd169`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round16.py` failed first, then passed; focused card suite `Ran 670 tests OK (skipped=34)`; count mirror 2 OK at 7475; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Detail rule bold cap left

- **Fault / gap:** The detail bright header rule started at the inner pad with no left cap, so its end read open under the header.
- **Fix:** Add a static 3 x 4 stone Detail rule bold cap left inside detailRuleBold at x 0, y -1, Color3.fromRGB(186, 176, 158) at 0.55, ZIndex 39. Fix commit `c9a333fed`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round17.py` failed first, then passed; focused card suite `Ran 671 tests OK (skipped=34)`; count mirror 2 OK at 7476; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Detail rule bold cap right

- **Fault / gap:** The detail bright header rule ended at the inner pad with no right cap, so its end read open under the header.
- **Fix:** Add a static 3 x 4 stone Detail rule bold cap right inside detailRuleBold at 3 px from the right, y -1, Color3.fromRGB(186, 176, 158) at 0.55, ZIndex 39. Fix commit `8ce24dc94`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round18.py` failed first, then passed; focused card suite `Ran 672 tests OK (skipped=34)`; count mirror 2 OK at 7477; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Reveal chip side rail right

- **Fault / gap:** The reveal chip had top, bottom and left inner rails but no right side rail, so the chip face read open at its right edge.
- **Fix:** Add a static Reveal chip side rail right inside revealChip at 7 px from the right, 10 px down, size 1 x height - 20, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `c007f5d50`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round19.py` failed first, then passed; focused card suite `Ran 673 tests OK (skipped=34)`; count mirror 2 OK at 7478; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Chip control fallback guard

- **Fault / gap:** When a chip name was whitespace-only and the id was control-only, the id passed the visible check before control cleanup, so the final cleaned chip text left no visible name.
- **Fix:** After the chip control cleanup, read the chip text with controls removed and reset it to the ? name when only the separator remains before the viewport width is read. Fix commit `803e0627c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass27/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass27_round20.py` failed first, then passed; focused card suite `Ran 675 tests OK (skipped=34)`; count mirror 2 OK at 7480; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

