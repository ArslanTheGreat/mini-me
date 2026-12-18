# Card look pass 37 - card flow static finish across title finishes, art top and floor ends, bond band ends and mount base caps (TEST ONLY)

Pass 37 follows the closed pass 36 (`docs/CARD-AUDIT-PASS36.md`) on the floating-cards lane. Pass 37 was free on newest fetched `origin/main` `43b0986a1`; pass 36 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass37/round-01..20`, one `card look pass 37` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass37_pin.py`.

Style rules kept: no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work. The `.env` `GITHUB_TOKEN` was rejected (HTTP 401); push used the repo's working path.

## Round 01 - Title lip cap left

- **Fault / gap:** The title lip under the top bar started bare on the left.
- **Fix:** Add a static stone Title lip cap left at 7, 6, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The title lip under the top bar ended bare on the right.
- **Fix:** Add a static stone Title lip cap right at 88, 6, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Title accent cap left

- **Fault / gap:** The title accent bar started bare on the left.
- **Fix:** Add a static stone Title accent cap left at 9, 33, 1 x 4, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Title accent cap right

- **Fault / gap:** The title accent bar ended bare on the right.
- **Fix:** Add a static stone Title accent cap right at 86, 33, 1 x 4, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Title rule cap left

- **Fault / gap:** The title rule line started bare on the left.
- **Fix:** Add a static stone Title rule cap left at 5, 36, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Title rule cap right

- **Fault / gap:** The title rule line ended bare on the right.
- **Fix:** Add a static stone Title rule cap right at 90, 36, 1 x 3, stone 186,176,158 at 0.5, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Title base cap left

- **Fault / gap:** The title base line started bare on the left.
- **Fix:** Add a static stone Title base cap left at 5, 37, 1 x 4, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Title base cap right

- **Fault / gap:** The title base line ended bare on the right.
- **Fix:** Add a static stone Title base cap right at 90, 37, 1 x 4, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Title edge cap top

- **Fault / gap:** The title edge strip started bare at the top.
- **Fix:** Add a static stone Title edge cap top at 6, 8, 5 x 1, stone 186,176,158 at 0.4, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Title edge cap bottom

- **Fault / gap:** The title edge strip ended bare at the bottom.
- **Fix:** Add a static stone Title edge cap bottom at 6, 35, 5 x 1, stone 186,176,158 at 0.4, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Bond band end left

- **Fault / gap:** The bond band inside the track started bare on the left.
- **Fix:** Add a static stone Bond band end left inside bondTrack at 0.04, 0.34, size 0.02 x 0.32, stone 186,176,158 at 0.55, ZIndex 5. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Bond band end right

- **Fault / gap:** The bond band inside the track ended bare on the right.
- **Fix:** Add a static stone Bond band end right inside bondTrack at 0.94, 0.34, size 0.02 x 0.32, stone 186,176,158 at 0.55, ZIndex 5. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Art top cap left

- **Fault / gap:** The art top line started bare on the left.
- **Fix:** Add a static stone Art top cap left at 5, 39, 1 x 3, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Art top cap right

- **Fault / gap:** The art top line ended bare on the right.
- **Fix:** Add a static stone Art top cap right at 90, 39, 1 x 3, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Art floor end left

- **Fault / gap:** The art floor bar started bare on the left.
- **Fix:** Add a static stone Art floor end left at 5, 87, 1 x 4, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Art floor end right

- **Fault / gap:** The art floor bar ended bare on the right.
- **Fix:** Add a static stone Art floor end right at 90, 87, 1 x 4, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Mount base cap left

- **Fault / gap:** The binder mount base started bare on the left.
- **Fix:** Add a static stone Mount base cap left inside mount at x 1, y CardArt.H + 1, 1 x 3, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Mount base cap right

- **Fault / gap:** The binder mount base ended bare on the right.
- **Fix:** Add a static stone Mount base cap right inside mount at x 1, -3, y CardArt.H + 1, 1 x 3, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Edge mount base cap left

- **Fault / gap:** The edge mount base started bare on the left.
- **Fix:** Add a static stone Edge mount base cap left inside edgeMount at x 1, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Edge mount base cap right

- **Fault / gap:** The edge mount base ended bare on the right.
- **Fix:** Add a static stone Edge mount base cap right inside edgeMount at x 1, -2, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 1. Fix commit `505fd7c85`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass37/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 37 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing-first baseline: `Ran 21 tests`, `FAILED (failures=21)`.
- Focused pass 37: `Ran 21 tests OK`.
- Focused card suite: `Ran 887 tests OK (skipped=34)`.
- `proof_ledger.py --check`: clean, `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4715 rows`.
- `queue_check.py`: `QUEUE OK`.
- Three BETA/map source pairs (`CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`) byte-identical with `cmp`.

## Owner Play checklist (one real proof is enough)

- [ ] 94. Open a card face at 320 px: the title lip caps, title accent caps, title rule caps, title base caps and title edge caps read closed and calm, with no gold, glow or tween.
- [ ] 95. Look at the art window and bond bar: the art top caps, art floor ends and bond band ends sit clean on both sides at 320 px.
- [ ] 96. Open the binder and selected card: the binder mount base caps and edge mount base caps sit clean; press B on the companion card to confirm it still hides; card art is unchanged; BuilderSans only.

Earlier pass checklists stay as written: pass 36 items 91-93, pass 35 items 88-90, pass 34 items 85-87, pass 33 items 82-84, pass 32 items 79-81, pass 31 items 74-76, pass 30 items 74-78 and earlier.

Pass 37 is closed on the repo side. Pass 38 is next free if briefed. TEST ONLY, 0 Studio Play frames.
