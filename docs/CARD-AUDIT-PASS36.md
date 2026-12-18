# Card look pass 36 - card flow static finish across art inset corners, art bars, plate rail feet and bond track caps (TEST ONLY)

Pass 36 follows the closed pass 35 (`docs/CARD-AUDIT-PASS35.md`) on the floating-cards lane. Pass 36 was free on newest fetched `origin/main` `71c6b8715`; pass 35 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass36/round-01..20`, one `card look pass 36` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass36_pin.py`.

Style rules kept: no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work. The `.env` `GITHUB_TOKEN` was rejected (HTTP 401); push used the repo's working path.

## Round 01 - Art inner corner top left

- **Fault / gap:** The art inset top and left lines met with an open top left corner.
- **Fix:** Add a static stone Art inner corner top left inside art at 3, 3, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Art inner corner top right

- **Fault / gap:** The art inset top and right lines met with an open top right corner.
- **Fix:** Add a static stone Art inner corner top right inside art at 79, 3, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Art inner corner bottom left

- **Fault / gap:** The art inset bottom and left lines met with an open bottom left corner.
- **Fix:** Add a static stone Art inner corner bottom left inside art at 3, 46, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Art inner corner bottom right

- **Fault / gap:** The art inset bottom and right lines met with an open bottom right corner.
- **Fix:** Add a static stone Art inner corner bottom right inside art at 79, 46, 2 x 2, stone 186,176,158 at 0.6, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Art header end left

- **Fault / gap:** The art header bar started bare on the left.
- **Fix:** Add a static stone Art header end left at 5, 39, 1 x 6, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Art header end right

- **Fault / gap:** The art header bar ended bare on the right.
- **Fix:** Add a static stone Art header end right at 90, 39, 1 x 6, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Art foot band end left

- **Fault / gap:** The art foot band started bare on the left.
- **Fix:** Add a static stone Art foot band end left at 5, 84, 1 x 6, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Art foot band end right

- **Fault / gap:** The art foot band ended bare on the right.
- **Fix:** Add a static stone Art foot band end right at 90, 84, 1 x 6, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Art rank line cap left

- **Fault / gap:** The art rank line started bare on the left.
- **Fix:** Add a static stone Art rank line cap left at 5, 87, 1 x 3, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Art rank line cap right

- **Fault / gap:** The art rank line ended bare on the right.
- **Fix:** Add a static stone Art rank line cap right at 90, 87, 1 x 3, stone 186,176,158 at 0.5, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Art base cap left

- **Fault / gap:** The art base line started bare on the left.
- **Fix:** Add a static stone Art base cap left at 5, 88, 1 x 3, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Art base cap right

- **Fault / gap:** The art base line ended bare on the right.
- **Fix:** Add a static stone Art base cap right at 90, 88, 1 x 3, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Stat plate rail foot left

- **Fault / gap:** The stat plate left rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Stat plate rail foot left inside statPlate at 0.02, 0.86, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Stat plate rail foot right

- **Fault / gap:** The stat plate right rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Stat plate rail foot right inside statPlate at 0.96, 0.86, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 5. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Tier ink plate rail foot left

- **Fault / gap:** The tier ink plate left rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Tier ink plate rail foot left inside tierInkPlate at 0.02, 0.85, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 6. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Tier ink plate rail foot right

- **Fault / gap:** The tier ink plate right rail stopped short of the plate base with no foot.
- **Fix:** Add a static stone Tier ink plate rail foot right inside tierInkPlate at 0.96, 0.85, size 0.02 x 0.04, stone 186,176,158 at 0.65, ZIndex 6. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Rarity strap end left

- **Fault / gap:** The rarity strap started bare on the left.
- **Fix:** Add a static stone Rarity strap end left at 5, 91, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Rarity strap end right

- **Fault / gap:** The rarity strap ended bare on the right.
- **Fix:** Add a static stone Rarity strap end right at 90, 91, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Bond track top rail cap left

- **Fault / gap:** The bond track top rail started bare on the left.
- **Fix:** Add a static stone Bond track top rail cap left inside bondTrack at 0.02, 0.04, size 0.02 x 0.12, stone 186,176,158 at 0.65, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Bond track top rail cap right

- **Fault / gap:** The bond track top rail ended bare on the right.
- **Fix:** Add a static stone Bond track top rail cap right inside bondTrack at 0.96, 0.04, size 0.02 x 0.12, stone 186,176,158 at 0.65, ZIndex 4. Fix commit `71256fa4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass36/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing-first baseline: `Ran 21 tests`, `FAILED (failures=21)`.
- Focused pass 36: `Ran 21 tests OK`.
- Focused card suite: `Ran 866 tests OK (skipped=34)`.
- `proof_ledger.py --check`: clean, `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4662 rows`.
- `queue_check.py`: `QUEUE OK`.
- Three BETA/map source pairs (`CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`) byte-identical with `cmp`.

## Owner Play checklist (one real proof is enough)

- [ ] 91. Open a card face at 320 px: the art inset corners top/bottom left/right read closed and calm, with no gold, glow or tween.
- [ ] 92. Look at the art window bars: the art header ends, art foot band ends, art rank line caps and art base caps sit clean on both sides at 320 px.
- [ ] 93. Open the page: the stat plate rail feet, tier ink plate rail feet, rarity strap ends and bond track top rail caps sit clean; press B on the companion card to confirm it still hides; card art is unchanged; BuilderSans only.

Earlier pass checklists stay as written: pass 35 items 88-90, pass 34 items 85-87, pass 33 items 82-84, pass 32 items 79-81, pass 31 items 74-76, pass 30 items 74-78 and earlier.

Pass 36 is closed on the repo side. Pass 37 is next free if briefed. TEST ONLY, 0 Studio Play frames.
