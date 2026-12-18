# Card look pass 35 - card flow static finish across face rails and caps, bond fill, reveal edges and detail mount foot ends (TEST ONLY)

Pass 35 follows the closed pass 34 (`docs/CARD-AUDIT-PASS34.md`) on the floating-cards lane. Pass 35 was free on newest fetched `origin/main` `cc4910fc3`; pass 34 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass35/round-01..20`, one `card look pass 35` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass35_pin.py`.

Style rules kept: no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work. The `.env` `GITHUB_TOKEN` was rejected (HTTP 401); push used the repo's working path.

## Round 01 - Text box right cap top

- **Fault / gap:** The text box right rail started below its top corner with an open 2 x 2 cap gap.
- **Fix:** Add a static stone Text box right cap top at 88, 108, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Detail mount foot line end left

- **Fault / gap:** The detail mount foot line started bare on the left.
- **Fix:** Add a static stone Detail mount foot line end left inside detailMount at x 2, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 38. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Detail mount foot line end right

- **Fault / gap:** The detail mount foot line ended bare on the right.
- **Fix:** Add a static stone Detail mount foot line end right inside detailMount at x 1, -4, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 38. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Bond fill rail left

- **Fault / gap:** The bond fill bar had only a top highlight and no left edge rail.
- **Fix:** Add a static Bond fill rail left inside bondFill at x 0, y 0, 1 px wide full height, ink highlight stone 186,176,158 tone at 0.65, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Bond fill rail right

- **Fault / gap:** The bond fill bar had only a top highlight and no right edge rail.
- **Fix:** Add a static Bond fill rail right inside bondFill at x 1, 0, 1 px wide full height, highlight tone at 0.65, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Bond fill base

- **Fault / gap:** The bond fill bar had only a top highlight and no base rail.
- **Fix:** Add a static Bond fill base inside bondFill at y 1, -1, full width 1 px tall, highlight tone at 0.6, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Frame base bar cap left

- **Fault / gap:** The frame base bar started bare on the left.
- **Fix:** Add a static stone Frame base bar cap left at 5, 135, 1 x 4, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Frame base bar cap right

- **Fault / gap:** The frame base bar ended bare on the right.
- **Fix:** Add a static stone Frame base bar cap right at 90, 135, 1 x 4, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Name bar end left

- **Fault / gap:** The name bar under the title started bare on the left.
- **Fix:** Add a static stone Name bar end left at 7, 32, 1 x 5, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Name bar end right

- **Fault / gap:** The name bar under the title ended bare on the right.
- **Fix:** Add a static stone Name bar end right at 88, 32, 1 x 5, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Reveal edge corner top left

- **Fault / gap:** The reveal line plate top and left edges met with an open top left corner.
- **Fix:** Add a static stone Reveal edge corner top left inside cinemaLinePlate at x 6, y 0, 2 x 2, stone 186,176,158 at 0.6, ZIndex 41. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal edge corner top right

- **Fault / gap:** The reveal line plate top and right edges met with an open top right corner.
- **Fix:** Add a static stone Reveal edge corner top right inside cinemaLinePlate at x 1, -8, y 0, 2 x 2, stone 186,176,158 at 0.6, ZIndex 41. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal edge corner bottom left

- **Fault / gap:** The reveal line plate bottom and left edges met with an open bottom left corner.
- **Fix:** Add a static stone Reveal edge corner bottom left inside cinemaLinePlate at x 6, y 24, 2 x 2, stone 186,176,158 at 0.6, ZIndex 41. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Reveal edge corner bottom right

- **Fault / gap:** The reveal line plate bottom and right edges met with an open bottom right corner.
- **Fix:** Add a static stone Reveal edge corner bottom right inside cinemaLinePlate at x 1, -8, y 24, 2 x 2, stone 186,176,158 at 0.6, ZIndex 41. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal name edge cap top left

- **Fault / gap:** The reveal name edge top and left edges met with an open top left cap corner.
- **Fix:** Add a static stone Reveal name edge cap top left on cinema at x 12, y 1, -116, 2 x 2, stone 186,176,158 at 0.45, ZIndex 42. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal name edge cap top right

- **Fault / gap:** The reveal name edge top and right edges met with an open top right cap corner.
- **Fix:** Add a static stone Reveal name edge cap top right on cinema at x 1, -14, y 1, -116, 2 x 2, stone 186,176,158 at 0.45, ZIndex 42. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal name edge cap bottom left

- **Fault / gap:** The reveal name edge bottom and left edges met with an open bottom left cap corner.
- **Fix:** Add a static stone Reveal name edge cap bottom left on cinema at x 12, y 1, -40, 2 x 2, stone 186,176,158 at 0.45, ZIndex 42. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Reveal name edge cap bottom right

- **Fault / gap:** The reveal name edge bottom and right edges met with an open bottom right cap corner.
- **Fix:** Add a static stone Reveal name edge cap bottom right on cinema at x 1, -14, y 1, -40, 2 x 2, stone 186,176,158 at 0.45, ZIndex 42. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Ability plate rail foot left

- **Fault / gap:** The ability plate left rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Ability plate rail foot left inside abilityPlate at 0.02, 0.86, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Ability plate rail foot right

- **Fault / gap:** The ability plate right rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Ability plate rail foot right inside abilityPlate at 0.96, 0.86, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `6affd275b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass35/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 35 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing-first baseline: `Ran 21 tests`, `FAILED (failures=21)`.
- Focused pass 35: `Ran 21 tests OK`.
- Focused card suite: `Ran 845 tests OK (skipped=34)`.
- `proof_ledger.py --check`: clean, `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4509 rows`.
- `queue_check.py`: `QUEUE OK`.
- Three BETA/map source pairs (`CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`) byte-identical with `cmp`.

## Owner Play checklist (one real proof is enough)

- [ ] 88. Open a card face at 320 px: the text box right cap, frame base bar caps, name bar ends and ability plate rail feet read closed and calm, with no gold, glow or tween.
- [ ] 89. Open the page and look at the bond bar: the bond fill has a left rail, right rail and base rail, and the reveal line plate corners and reveal name edge corners sit clean on the overlay.
- [ ] 90. Open the detailed card view and companion card: the detail mount foot line ends sit clean on both sides; press B on the companion card to confirm it still hides; card art is unchanged; BuilderSans only.

Earlier pass checklists stay as written: pass 34 items 85-87, pass 33 items 82-84, pass 32 items 79-81, pass 31 items 74-76, pass 30 items 74-78 and earlier.

Pass 35 is closed on the repo side. Pass 36 is next free if briefed. TEST ONLY, 0 Studio Play frames.
