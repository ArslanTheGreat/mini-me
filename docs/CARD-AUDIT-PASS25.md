# Card look pass 25 - card face, tap page, edge mount, detail and reveal finish plus odd-data guards (TEST ONLY)

Pass 25 follows pass 24 (`docs/CARD-AUDIT-PASS24.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass25/`, adds one `card look pass 25` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 25 brief: finish quiet name plate base corners, text box base corners, description foot corners, page title corners, rarity divider caps, edge mount bottom corners, detail title plate rails, reveal name plate side rails and reveal chip rails; then close odd-data gaps around a control-character draw name fallback and an infinite reveal chip viewport width.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Name plate base corner left

- **Fault / gap:** The name plate side lines stopped at y 33 while the base line sat at y 34, leaving a one pixel gap at the bottom left corner.
- **Fix:** Add a static 1 x 1 stone Name plate base corner left at x 10, y 33, FRAME_RIM at 0.65, ZIndex 4. Fix commit `b24c8c483`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round01.py` failed first, then passed; focused card suite `Ran 613 tests OK (skipped=34)`; count mirror 2 OK at 7333; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Name plate base corner right

- **Fault / gap:** The name plate side lines stopped at y 33 while the base line sat at y 34, leaving a one pixel gap at the bottom right corner.
- **Fix:** Add a static 1 x 1 stone Name plate base corner right at x 85, y 33, FRAME_RIM at 0.65, ZIndex 4. Fix commit `5dbb4a4d8`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round02.py` failed first, then passed; focused card suite `Ran 614 tests OK (skipped=34)`; count mirror 2 OK at 7334; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Text box base corner left

- **Fault / gap:** The text box side line ended at x 8 while the base line started at x 10, leaving a two pixel notch at the bottom left corner.
- **Fix:** Add a static 2 x 1 stone Text box base corner left at x 8, y 131, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `315882dc1`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round03.py` failed first, then passed; focused card suite `Ran 615 tests OK (skipped=34)`; count mirror 2 OK at 7335; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Text box base corner right

- **Fault / gap:** The text box right line ended at x 88 while the base line ended at x 86, leaving a notch at the bottom right corner.
- **Fix:** Add a static 2 x 1 stone Text box base corner right at x 86, y 131, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `347bee8be`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round04.py` failed first, then passed; focused card suite `Ran 616 tests OK (skipped=34)`; count mirror 2 OK at 7336; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Description foot corner left

- **Fault / gap:** The description box side line stopped at y 0.88 while the foot band started at y 0.94, leaving the bottom left corner open.
- **Fix:** Add a static Description foot corner left inside sentenceBox at scale 0.04, 0.88, size 0.015 x 0.06, FRAME_RIM at 0.55, ZIndex 2. Fix commit `1db2589c0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round05.py` failed first, then passed; focused card suite `Ran 617 tests OK (skipped=34)`; count mirror 2 OK at 7337; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Description foot corner right

- **Fault / gap:** The description box right line stopped at y 0.88 while the foot band started at y 0.94, leaving the bottom right corner open.
- **Fix:** Add a static Description foot corner right inside sentenceBox at scale 0.945, 0.88, size 0.015 x 0.06, FRAME_RIM at 0.7, ZIndex 2. Fix commit `71626f93b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round06.py` failed first, then passed; focused card suite `Ran 618 tests OK (skipped=34)`; count mirror 2 OK at 7338; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page title corner left

- **Fault / gap:** The page title start line stopped at y 0.16 while the title base sat at y 0.164, leaving the lower left corner open.
- **Fix:** Add a static Page title corner left at scale 0.066, 0.16, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `0251f290c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round07.py` failed first, then passed; focused card suite `Ran 619 tests OK (skipped=34)`; count mirror 2 OK at 7339; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page title corner right

- **Fault / gap:** The page title end line stopped at y 0.16 while the title base sat at y 0.164, leaving the lower right corner open.
- **Fix:** Add a static Page title corner right at scale 0.934, 0.16, size 0.004 x 0.004, FRAME_RIM at 0.6, ZIndex 2. Fix commit `4546eb894`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round08.py` failed first, then passed; focused card suite `Ran 620 tests OK (skipped=34)`; count mirror 2 OK at 7340; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Rarity divider cap top

- **Fault / gap:** The rarity divider vertical line started at y 94 with no top cap, so its top end read open beside the rank badge.
- **Fix:** Add a static 3 x 1 stone Rarity divider cap top at x 67, y 93, FRAME_RIM at 0.55, ZIndex 4. Fix commit `966219098`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round09.py` failed first, then passed; focused card suite `Ran 621 tests OK (skipped=34)`; count mirror 2 OK at 7341; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Rarity divider cap bottom

- **Fault / gap:** The rarity divider vertical line ended at y 102 with no bottom cap, so its foot read open beside the rank badge.
- **Fix:** Add a static 3 x 1 stone Rarity divider cap bottom at x 67, y 102, FRAME_RIM at 0.55, ZIndex 4. Fix commit `681af4c15`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round10.py` failed first, then passed; focused card suite `Ran 622 tests OK (skipped=34)`; count mirror 2 OK at 7342; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Edge mount corner bottom left

- **Fault / gap:** The edge mount side line and foot band met without a quiet outer corner piece, so the bottom left corner read open on the party edge.
- **Fix:** Add a static 1 x 2 stone Edge mount corner bottom left inside edgeMount at x 1, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 1. Fix commit `2fb0ba0da`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round11.py` failed first, then passed; focused card suite `Ran 623 tests OK (skipped=34)`; count mirror 2 OK at 7343; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Edge mount corner bottom right

- **Fault / gap:** The edge mount side line and foot band met without a quiet outer corner piece, so the bottom right corner read open on the party edge.
- **Fix:** Add a static 1 x 2 stone Edge mount corner bottom right inside edgeMount at x 1 from the right, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 1. Fix commit `930e7a7db`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round12.py` failed first, then passed; focused card suite `Ran 624 tests OK (skipped=34)`; count mirror 2 OK at 7344; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail title plate rail top

- **Fault / gap:** The detail title plate had no quiet inner rail at the top, so the title field read open inside the header.
- **Fix:** Add a static Detail title plate rail top inside detailTitlePlate at 6 px left inset, 2 px down, size width - 12 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `685394999`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round13.py` failed first, then passed; focused card suite `Ran 625 tests OK (skipped=34)`; count mirror 2 OK at 7345; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail title plate rail bottom

- **Fault / gap:** The detail title plate had no quiet inner rail at the bottom, so the title field read open at its base.
- **Fix:** Add a static Detail title plate rail bottom inside detailTitlePlate at 6 px left inset, 2 px up from the bottom, size width - 12 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 39. Fix commit `bf108eb0d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round14.py` failed first, then passed; focused card suite `Ran 626 tests OK (skipped=34)`; count mirror 2 OK at 7346; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal name plate rail left

- **Fault / gap:** The reveal name plate had top and bottom inner rails but no side rail at the left, so the name field read open inside the frame.
- **Fix:** Add a static Reveal name plate rail left inside cinemaNamePlate at 2 px left inset, 3 px down, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `96f71157d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round15.py` failed first, then passed; focused card suite `Ran 627 tests OK (skipped=34)`; count mirror 2 OK at 7347; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal name plate rail right

- **Fault / gap:** The reveal name plate had top and bottom inner rails but no side rail at the right, so the name field read open inside the frame.
- **Fix:** Add a static Reveal name plate rail right inside cinemaNamePlate at 3 px from the right, 3 px down, size 1 x height - 6, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `5b639cb61`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round16.py` failed first, then passed; focused card suite `Ran 628 tests OK (skipped=34)`; count mirror 2 OK at 7348; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal chip top rail

- **Fault / gap:** The reveal chip had a rounded stroke but no quiet inner rail at the top, so the chip face read plain next to the finished frames.
- **Fix:** Add a static Reveal chip top rail inside revealChip at 8 px left inset, 2 px down, size width - 16 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `abf08503d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round17.py` failed first, then passed; focused card suite `Ran 629 tests OK (skipped=34)`; count mirror 2 OK at 7349; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Reveal chip bottom rail

- **Fault / gap:** The reveal chip had a rounded stroke but no quiet inner rail at the bottom, so the chip face read plain next to the finished frames.
- **Fix:** Add a static Reveal chip bottom rail inside revealChip at 8 px left inset, 3 px up from the bottom, size width - 16 x 1, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `c9609ddc6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round18.py` failed first, then passed; focused card suite `Ran 630 tests OK (skipped=34)`; count mirror 2 OK at 7350; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Draw name control fallback guard

- **Fault / gap:** When g.name was blank or control-only and g.id was a string with control characters, draw fell back to the raw id without cleaning it, so control bytes reached the name label.
- **Fix:** After the existing id fallback, clean control characters from displayName and fall back to ? if nothing visible remains before the zone name is read. Fix commit `ca16b481f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round19.py` failed first, then passed; focused card suite `Ran 631 tests OK (skipped=34)`; count mirror 2 OK at 7351; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Chip viewport width infinity guard

- **Fault / gap:** The reveal chip width guard handled NaN and low viewport widths but not positive infinity, so an infinite camera width fell through the 390 px height test and picked the 42 px chip height instead of the narrow fallback.
- **Fix:** After chipW is clamped, if chipViewW is infinite set it to the 320 px fallback before the chip height expression, so the chip picks 34 px height. Fix commit `88103bc40`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass25/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass25_round20.py` failed first, then passed; focused card suite `Ran 633 tests OK (skipped=34)`; count mirror 2 OK at 7353; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 25 is closed on the repo side. 20 fresh rounds (18 static finish rounds and 2 odd-data guards) plus the pass 25 guard in round 20 make 21 new tests. Fix commits run from R1 `b24c8c483` to R20 `88103bc40`; helper `scripts/test/card_pass25_pin.py`; 20 round tests under `scripts/test/test_card_pass25_round01..20.py`; 60 proof files under `captures/card-audit-pass25/round-01..20/` (40 SVG mockups and 20 `proof.md`); 20 hashed `card look pass 25` TEST ONLY ledger rows; per-round Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`.
- **Checks:** focused pass 25 `Ran 21 tests OK`; focused pass 24 `Ran 21 tests OK`; focused pass 23 `Ran 21 tests OK`; focused pass 22 `Ran 21 tests OK`; focused card suite `Ran 633 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7403; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3941 rows`); `queue_check.py` `QUEUE OK`; `test_map_audit_loop` `Ran 9 tests OK`; `maintain.py --check --tests 7403` consistent; all three card BETA/map source pairs byte-identical. Full suite on the final merged tree: `Ran 7403 tests in 141.647s`, `FAILED (failures=10, skipped=1883)` = 2 queue tests from duplicated NEXT items at the merge (fixed by collapsing NEXT to five; `test_queue_check` `Ran 8 tests OK`; `queue_check.py` `QUEUE OK`) plus 8 outside-lane baseline world/map failures (`test_world_pass4_round20` x2, `test_world_pass4_round8` x2, `test_world_pass5_round3` x1, `test_map_pass19_round19` x1, `test_map_pass2_round3` x1, `test_world_pass12_round10` x1), not touched; no card-lane failure.
- **Merge close on current main:** merged origin/main `139e5297c` at `c50bf89fa` then origin/main `5ce878577` at `1621c7ce5`, keeping both sides on `BOARD-BUFFY.md`. Mirror synced to 7403; NEXT queue collapsed to five items; full suite 7403 tests with 8 outside-lane baseline failures after the 2 queue tests passed.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed.

## Studio Play checklist owed on TahaLaptop (pass 24 and earlier kept, plus pass 25 additions)

Pass 24 checklist items 46-50 stay as written in `docs/CARD-AUDIT-PASS24.md`, pass 23 items 41-45 stay as written in `docs/CARD-AUDIT-PASS23.md`, pass 22 items 36-40 stay as written in `docs/CARD-AUDIT-PASS22.md`, and pass 21 items 30-35 stay as written in `docs/CARD-AUDIT-PASS21.md`. Pass 25 adds:

51. Card face at 320 px: Name plate base corner left/right (R1, R2), Text box base corner left/right (R3, R4), Description foot corner left/right (R5, R6), Page title corner left/right (R7, R8) and Rarity divider cap top/bottom (R9, R10) close their corners quietly with no clipped name, text or art and no thick edge.
52. Tap page at 320 px: Description foot corners (R5, R6) and Page title corners (R7, R8) sit inside the page with no overlap on sentence or title text and no edge gap.
53. Party edge mount at 320 px: Edge mount corner bottom left/right (R11, R12) cap the bottom outer corners quietly with no thick edge or HUD overlap.
54. Detail panel and reveal cinema at 320 px: Detail title plate rail top/bottom (R13, R14), Reveal name plate rail left/right (R15, R16) and Reveal chip top/bottom rail (R17, R18) sit quiet inside their frames with no clipped title, name or chip text and no new frame edge.
55. Bad-data safety at 320 px: a control-character draw name fallback is cleaned before the name label (R19), and an infinite camera viewport width falls back to 320 px and the 34 px chip height (R20); no card, page or chip shows an Output error or missing text.

