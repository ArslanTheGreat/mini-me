# Card look pass 24 - card face, tap page, detail mount and reveal finish plus odd-data guards (TEST ONLY)

Pass 24 follows pass 23 (`docs/CARD-AUDIT-PASS23.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass24/`, adds one `card look pass 24` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 24 brief: finish quiet name plate top corners, text box top corners, rank badge back foot, page stat corners, heritage plate rails, detail and reveal mount side foot caps, reveal name plate rails and reveal line side edges; then close odd-data gaps around a non-string pending id, non-finite chip placement position and an infinite reveal name width. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Name plate corner left

- **Fault / gap:** The name plate had side lines that started at y 12 below the top line at y 10, leaving a one pixel gap at the top left corner.
- **Fix:** Add a static 1 x 1 stone Name plate corner left at x 10, y 11, FRAME_RIM at 0.65, ZIndex 4. Fix commit `291b4f18f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round01.py` failed first, then passed; focused card suite `Ran 592 tests OK (skipped=34)`; count mirror 2 OK at 7271; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Name plate corner right

- **Fault / gap:** The name plate had side lines that started at y 12 below the top line at y 10, leaving a one pixel gap at the top right corner.
- **Fix:** Add a static 1 x 1 stone Name plate corner right at x 85, y 11, FRAME_RIM at 0.65, ZIndex 4. Fix commit `dcd5ff1df`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round02.py` failed first, then passed; focused card suite `Ran 593 tests OK (skipped=34)`; count mirror 2 OK at 7272; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Text box top corner left

- **Fault / gap:** The text box top line started at x 10 while the side line sat at x 8, leaving a two pixel notch at the top left corner.
- **Fix:** Add a static 2 x 1 stone Text box top corner left at x 8, y 107, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `6561921b7`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round03.py` failed first, then passed; focused card suite `Ran 594 tests OK (skipped=34)`; count mirror 2 OK at 7273; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Text box top corner right

- **Fault / gap:** The text box top line ended at x 86 while the right line sat at x 87, leaving a notch at the top right corner.
- **Fix:** Add a static 2 x 1 stone Text box top corner right at x 86, y 107, Color3.fromRGB(186, 176, 158) at 0.6, ZIndex 4. Fix commit `008e44299`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round04.py` failed first, then passed; focused card suite `Ran 595 tests OK (skipped=34)`; count mirror 2 OK at 7274; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Rank badge back foot

- **Fault / gap:** The rank badge back had rounded corners but no quiet foot line, so the badge bottom faded into the art edge.
- **Fix:** Add a static 14 x 1 stone Rank badge back foot inside rankBadgeBack at x 2, y 15, FRAME_RIM at 0.55, ZIndex 4. Fix commit `e0e4bc88c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round05.py` failed first, then passed; focused card suite `Ran 596 tests OK (skipped=34)`; count mirror 2 OK at 7275; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page stat corner left

- **Fault / gap:** The page stat strip had a top edge and side rails but no corner piece between the top edge at 0.18 and the side rail at 0.24, so the left corner read open.
- **Fix:** Add a static Page stat corner left inside statStrip at scale 0.04, 0.18, size 0.015 x 0.06, FRAME_RIM at 0.6, ZIndex 2. Fix commit `3f9004bb5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round06.py` failed first, then passed; focused card suite `Ran 597 tests OK (skipped=34)`; count mirror 2 OK at 7276; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page stat corner right

- **Fault / gap:** The page stat strip had no corner piece between the top edge at 0.18 and the right rail at 0.24, so the right corner read open.
- **Fix:** Add a static Page stat corner right inside statStrip at scale 0.965, 0.18, size 0.015 x 0.06, FRAME_RIM at 0.7, ZIndex 2. Fix commit `325538d3c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round07.py` failed first, then passed; focused card suite `Ran 598 tests OK (skipped=34)`; count mirror 2 OK at 7277; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Heritage plate top rail

- **Fault / gap:** The heritage plate was a plain dark box with no inner top rail, so the heritage strip read flat against the page.
- **Fix:** Add a static Heritage plate top rail inside heritagePlate at scale 0.02, 0.06, size 0.96 x 0.04, TITLE_HIGHLIGHT_INK at 0.55, ZIndex 5. Fix commit `52da487e6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round08.py` failed first, then passed; focused card suite `Ran 599 tests OK (skipped=34)`; count mirror 2 OK at 7278; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Heritage plate base rail

- **Fault / gap:** The heritage plate had no inner base rail, so the bottom edge fell away into the page base.
- **Fix:** Add a static Heritage plate base rail inside heritagePlate at scale 0.02, 0.90, size 0.96 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `1b0ef5aba`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round09.py` failed first, then passed; focused card suite `Ran 600 tests OK (skipped=34)`; count mirror 2 OK at 7279; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Detail mount side foot left

- **Fault / gap:** The detail mount side lines stopped at y 2 from the bottom above the foot band with no side foot caps, so the lower left corner looked open.
- **Fix:** Add a static 1 x 1 stone Detail mount side foot left inside detailMount at x 1, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `6f3064cf6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round10.py` failed first, then passed; focused card suite `Ran 601 tests OK (skipped=34)`; count mirror 2 OK at 7280; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Detail mount side foot right

- **Fault / gap:** The detail mount side lines stopped at y 2 from the bottom above the foot band with no side foot caps, so the lower right corner looked open.
- **Fix:** Add a static 1 x 1 stone Detail mount side foot right inside detailMount at x 1 from the right, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 38. Fix commit `95d225003`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round11.py` failed first, then passed; focused card suite `Ran 602 tests OK (skipped=34)`; count mirror 2 OK at 7281; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal mount side foot left

- **Fault / gap:** The reveal mount side lines stopped above the foot band with no side foot caps, so the lower left corner of the cinema mount looked open.
- **Fix:** Add a static 1 x 1 stone Reveal mount side foot left inside cinemaMount at x 2, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `e364e785d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round12.py` failed first, then passed; focused card suite `Ran 603 tests OK (skipped=34)`; count mirror 2 OK at 7282; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal mount side foot right

- **Fault / gap:** The reveal mount side lines stopped above the foot band with no side foot caps, so the lower right corner of the cinema mount looked open.
- **Fix:** Add a static 1 x 1 stone Reveal mount side foot right inside cinemaMount at x 1 from the right, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 40. Fix commit `7f9048ad3`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round13.py` failed first, then passed; focused card suite `Ran 604 tests OK (skipped=34)`; count mirror 2 OK at 7283; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Reveal name plate rail top

- **Fault / gap:** The reveal name plate had outer edge lines but no quiet inner rail at the top, so the name field read open inside the frame.
- **Fix:** Add a static Reveal name plate rail top inside cinemaNamePlate at 2 px inset, size width - 4 x 1, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `f8a5d316b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round14.py` failed first, then passed; focused card suite `Ran 605 tests OK (skipped=34)`; count mirror 2 OK at 7284; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal name plate rail bottom

- **Fault / gap:** The reveal name plate had outer edge lines but no quiet inner rail at the bottom, so the name field read open at its base.
- **Fix:** Add a static Reveal name plate rail bottom inside cinemaNamePlate at 2 px left inset, 3 px up from the bottom, size width - 4 x 1, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `4a86507c1`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round15.py` failed first, then passed; focused card suite `Ran 606 tests OK (skipped=34)`; count mirror 2 OK at 7285; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal line edge left

- **Fault / gap:** The reveal line plate had top and bottom edge lines but no side edge lines, so the hint strip read open at the left.
- **Fix:** Add a static 1 x 24 stone Reveal line edge left inside cinemaLinePlate at x 6, y 1, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 41. Fix commit `5bad7a9d4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round16.py` failed first, then passed; focused card suite `Ran 607 tests OK (skipped=34)`; count mirror 2 OK at 7286; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal line edge right

- **Fault / gap:** The reveal line plate had top and bottom edge lines but no side edge lines, so the hint strip read open at the right.
- **Fix:** Add a static 1 x 24 stone Reveal line edge right inside cinemaLinePlate at x 7 px from the right, y 1, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 41. Fix commit `0c9598d38`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round17.py` failed first, then passed; focused card suite `Ran 608 tests OK (skipped=34)`; count mirror 2 OK at 7287; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Awaits picture non-string id guard

- **Fault / gap:** CardArt.awaitsPicture rejected only a non-table row, so a table row with a non-string id (boolean, table or number) still walked all 22 pending string ids even though none can match.
- **Fix:** Return false early when g.id is not a string, before the pending list walk. Fix commit `c6b93c412`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round18.py` failed first, then passed; focused card suite `Ran 609 tests OK (skipped=34)`; count mirror 2 OK at 7288; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Chip placement position guard

- **Fault / gap:** placeRevealChip used gui.AbsolutePosition.X and Y raw in the narrow-phone position math, so a NaN or infinite gui offset flowed into UDim2.fromOffset.
- **Fix:** Read gui.AbsolutePosition into px and py, clamp non-finite values to 0, and use px and py in the narrow-phone chip position. Fix commit `e9c511a15`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round19.py` failed first, then passed; focused card suite `Ran 610 tests OK (skipped=34)`; count mirror 2 OK at 7289; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Reveal name width infinity guard

- **Fault / gap:** The reveal name width guard handled NaN and low viewport widths but not positive infinity, so an infinite camera viewport width fell through to the 26 px name size instead of the 320 px fallback 23 px size.
- **Fix:** When nameW is infinite, set nameW to 320 and set cinemaName.TextSize to 23 after the existing width-size line. Fix commit `1995840d6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass24/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass24_round20.py` failed first, then passed; focused card suite `Ran 612 tests OK (skipped=34)`; count mirror 2 OK at 7291; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out - pass 24 on the repo side (TEST ONLY)

- **Closed rounds:** 20 fresh rounds: 17 static finish rounds (Name plate corner left, Name plate corner right, Text box top corner left, Text box top corner right, Rank badge back foot, Page stat corner left, Page stat corner right, Heritage plate top rail, Heritage plate base rail, Detail mount side foot left, Detail mount side foot right, Reveal mount side foot left, Reveal mount side foot right, Reveal name plate rail top, Reveal name plate rail bottom, Reveal line edge left, Reveal line edge right) and 3 odd-data guard fixes (Awaits picture non-string id guard, Chip placement position guard, Reveal name width infinity guard). R20 also carries the pass 24 guard test, so 21 new tests total; suite grew from 7270 to 7291.
- **Fix commits:** R1 `291b4f18f`, R2 `dcd5ff1df`, R3 `6561921b7`, R4 `008e44299`, R5 `e0e4bc88c`, R6 `3f9004bb5`, R7 `325538d3c`, R8 `52da487e6`, R9 `1b0ef5aba`, R10 `6f3064cf6`, R11 `95d225003`, R12 `e364e785d`, R13 `7f9048ad3`, R14 `f8a5d316b`, R15 `4a86507c1`, R16 `5bad7a9d4`, R17 `0c9598d38`, R18 `c6b93c412`, R19 `e9c511a15`, R20 `1995840d6`. Proof commits run from R1 `beb980cef` to R20 `24b8f2add`.
- **Files:** changed source only `projects/hidden-gems-beta/src/shared/CardArt.luau` + `projects/hidden-gems/Shared/CardArt.luau` and `projects/hidden-gems-beta/src/client/GirlCardsClient.luau` + `projects/hidden-gems/Client/GirlCardsClient.luau`; `GirlCompanions.luau` stayed byte-identical. Helper `scripts/test/card_pass24_pin.py`; 20 round tests; 60 tracked proof files under `captures/card-audit-pass24/round-01..20/` (40 SVG + 20 `proof.md`); 20 hashed `card look pass 24` TEST ONLY ledger rows; per-round and close-out Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`.
- **Checks on the pass 24 tree before main merge:** focused pass 24 `python3 -m unittest discover -s scripts/test -p 'test_card_pass24_round*.py'` `Ran 21 tests`, `OK`; focused pass 23 `Ran 21 tests`, `OK`; focused pass 22 `Ran 21 tests`, `OK`; focused card suite `python3 -m unittest discover -s scripts/test -p 'test_card*.py'` `Ran 612 tests`, `OK (skipped=34)`; `python3 -m unittest scripts.test.test_count_mirror` `Ran 2 tests`, `OK` at 7291; `python3 scripts/proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3854 rows`); `python3 scripts/queue_check.py` `QUEUE OK`; `test_map_audit_loop` `Ran 9 tests`, `OK`; `maintain.py --check --tests 7291` consistent; `cmp` shows all three BETA/map source pairs byte-identical. Full suite: `Ran 7291 tests in 142.238s`, `FAILED (failures=8, skipped=1883)` = 8 outside-lane failures (`test_world_pass4_round20` x2, `test_world_pass4_round8` x2, `test_world_pass5_round3` x1, `test_map_pass19_round19` x1, `test_map_pass2_round3` x1, `test_world_pass12_round10` x1), not touched.
- **Merge close on current main:** merged origin/main `adca948da` (guardian sweep 24, NPC pass 24, pickaxe arm-follow, pickaxe feel pass 57) into `2bfe4e652` keeping both sides. Mirror synced to 7332; focused pass 24 `Ran 21 tests`, `OK`; focused pass 23 `Ran 21 tests`, `OK`; focused pass 22 `Ran 21 tests`, `OK`; focused card suite `Ran 612 tests`, `OK (skipped=34)`; count mirror `Ran 2 tests`, `OK` at 7332; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3888 rows`); `queue_check.py` `QUEUE OK`; `test_map_audit_loop` `Ran 9 tests`, `OK`; `maintain.py --check --tests 7317` consistent; all three BETA/map card source pairs byte-identical. Full suite on merged tree: `Ran 7332 tests in 151.673s`, `FAILED (failures=16, skipped=1883)` = the 8 baseline outside-lane failures plus 8 outside-lane movement stale pins (`PickaxeCarry.luau runs at or after MoveStride` in `test_movement_pass2`, `test_movement_pass4`, `test_movement_pass5`, `test_movement_pass6`, `test_movement_pass7`, `test_movement_pass8`, `test_movement_pass9`, `test_movement_pass10`) from merged pickaxe arm-follow writer order, none touched and no card-lane failure.
- **Outcome:** pass 24 closed on the repo side; pass 25 is next free. Studio Play checklist below is still owed on TahaLaptop.

## Studio Play checklist owed on TahaLaptop (pass 21, pass 22 and pass 23 checklist kept, plus pass 24 additions)

Pass 23 checklist items 41-45 stay as written in `docs/CARD-AUDIT-PASS23.md`, pass 22 items 36-40 stay as written in `docs/CARD-AUDIT-PASS22.md`, and pass 21 items 30-35 stay as written in `docs/CARD-AUDIT-PASS21.md`. Pass 24 adds:

46. Card face at 320 px: Name plate corner left/right (R1, R2), Text box top corner left/right (R3, R4) and Rank badge back foot (R5) close their corners quietly with no clipped name, text or art and no thick edge.
47. Tap page at 320 px: Page stat corner left/right (R6, R7) and Heritage plate top/base rail (R8, R9) sit inside their frames with no overlap on stat text or heritage text and no edge gap.
48. Detail mount at 320 px: Detail mount side foot left/right (R10, R11) cap the side lines above the foot band with no thick edge, gap or HUD overlap.
49. Reveal cinema at 320 px: Reveal mount side foot left/right (R12, R13), Reveal name plate rail top/bottom (R14, R15) and Reveal line edge left/right (R16, R17) sit quiet inside the mount with no clipped name or hint text and no new frame edge.
50. Bad-data safety at 320 px: a pending-list row with a non-string id is rejected cleanly (R18), chip placement uses a finite position fallback (R19), an infinite camera width falls back to the 23 px reveal name size (R20), and no card or page shows an Output error or missing text.
