# Card look pass 34 - card flow static finish across reveal mount, companion back and face band (TEST ONLY)

Pass 34 follows the closed pass 33 (`docs/CARD-AUDIT-PASS33.md`) on the floating-cards lane. Pass 34 was free on newest fetched `origin/main` `0dc96b158`; pass 33 stayed closed and untouched. 20 fresh rounds in byte-identical `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` BETA+map copies, each with a test that failed first then a real fix, focused pass, proof under `captures/card-audit-pass34/round-01..20`, one `card look pass 34` TEST ONLY ledger row, and the committed helper `scripts/test/card_pass34_pin.py`.

Style rules kept: no tween, gold, purple, rainbow, glow or halo added; BuilderSans only; stone `186,176,158` and ink `23,19,16`; one `TextScaled = true` in CardArt; the companion card hides with B; card art untouched; cards readable and bold at 320 px. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files and protected `Pickaxe.luau` untouched; no movement work; no mine interior work. The `.env` `GITHUB_TOKEN` was rejected (HTTP 401); push used the repo's working path.

## Round 01 - Reveal mount corner top left

- **Fault / gap:** The reveal mount top edge and left side met with an open top left corner.
- **Fix:** Add a static stone Reveal mount corner top left inside cinemaMount at x 1, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round01.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Reveal mount corner top right

- **Fault / gap:** The reveal mount top edge and right side met with an open top right corner.
- **Fix:** Add a static stone Reveal mount corner top right inside cinemaMount at x 1, -2, y 1, 1 x 1, stone 186,176,158 at 0.6, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round02.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Reveal mount corner bottom left

- **Fault / gap:** The reveal mount left side stopped at the bottom with an open bottom left corner.
- **Fix:** Add a static stone Reveal mount corner bottom left inside cinemaMount at x 1, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round03.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Reveal mount corner bottom right

- **Fault / gap:** The reveal mount right side stopped at the bottom with an open bottom right corner.
- **Fix:** Add a static stone Reveal mount corner bottom right inside cinemaMount at x 1, -2, y 1, -2, 1 x 2, stone 186,176,158 at 0.6, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round04.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Reveal mount rail cap left

- **Fault / gap:** The reveal mount top rail started bare on the left.
- **Fix:** Add a static stone Reveal mount rail cap left inside cinemaMount at x 8, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round05.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Reveal mount rail cap right

- **Fault / gap:** The reveal mount top rail ended bare on the right.
- **Fix:** Add a static stone Reveal mount rail cap right inside cinemaMount at x 1, -10, y 2, 2 x 3, stone 186,176,158 at 0.65, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round06.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Reveal foot line end left

- **Fault / gap:** The reveal mount foot line started bare on the left.
- **Fix:** Add a static stone Reveal foot line end left inside cinemaMount at x 2, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round07.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Reveal foot line end right

- **Fault / gap:** The reveal mount foot line ended bare on the right.
- **Fix:** Add a static stone Reveal foot line end right inside cinemaMount at x 1, -4, y 1, -4, 2 x 1, stone 186,176,158 at 0.75, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round08.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Reveal foot band cap left

- **Fault / gap:** The reveal foot band started bare on the left with no end cap.
- **Fix:** Add a static stone Reveal foot band cap left inside cinemaFootBand at x 0, y -1, 1 x 4, stone 186,176,158 at 0.55, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round09.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Reveal foot band cap right

- **Fault / gap:** The reveal foot band ended bare on the right with no end cap.
- **Fix:** Add a static stone Reveal foot band cap right inside cinemaFootBand at x 1, -1, y -1, 1 x 4, stone 186,176,158 at 0.55, ZIndex 40. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round10.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Back spine upper neck

- **Fault / gap:** The companion back spine line stopped short of its top marker.
- **Fix:** Add a static stone Back spine upper neck inside backSpine at 0.5, 0.09, size 1 x 0.13, stone 186,176,158 at 0.75, ZIndex 0. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round11.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Back spine lower neck

- **Fault / gap:** The companion back spine line stopped short of its foot marker.
- **Fix:** Add a static stone Back spine lower neck inside backSpine at 0.5, 0.91, size 1 x 0.13, stone 186,176,158 at 0.75, ZIndex 0. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round12.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Back frame top rail

- **Fault / gap:** The companion back frame top corners left the top rail gap open between them.
- **Fix:** Add a static stone Back frame top rail inside back at 0.5, 0.048, size 0.78 x 0.015, stone 186,176,158 at 0.6, ZIndex 0. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round13.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Back frame base rail

- **Fault / gap:** The companion back frame bottom corners left the base rail gap open between them.
- **Fix:** Add a static stone Back frame base rail inside back at 0.5, 0.952, size 0.78 x 0.015, stone 186,176,158 at 0.6, ZIndex 0. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round14.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Back medallion end cap left

- **Fault / gap:** The companion back medallion bar started bare on the left.
- **Fix:** Add a static stone Back medallion end cap left inside backMedallion at 0.225, 0.5, size 0.02 x 0.14, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round15.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Back medallion end cap right

- **Fault / gap:** The companion back medallion bar ended bare on the right.
- **Fix:** Add a static stone Back medallion end cap right inside backMedallion at 0.755, 0.5, size 0.02 x 0.14, stone 186,176,158 at 0.5, ZIndex 1. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round16.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Band rule cap top

- **Fault / gap:** The band rule line on the card edge started bare at the top with no cap.
- **Fix:** Add a static stone Band rule cap top at 8, 5, 3 x 1, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round17.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Band rule cap bottom

- **Fault / gap:** The band rule line on the card edge ended bare at the bottom with no cap.
- **Fix:** Add a static stone Band rule cap bottom at 8, 134, 3 x 1, stone 186,176,158 at 0.55, ZIndex 4. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round18.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Band lip cap top

- **Fault / gap:** The band lip line on the card edge started bare at the top with no cap.
- **Fix:** Add a static stone Band lip cap top at 7, 5, 3 x 1, stone 186,176,158 at 0.4, ZIndex 5. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round19.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Band lip cap bottom

- **Fault / gap:** The band lip line on the card edge ended bare at the bottom with no cap.
- **Fix:** Add a static stone Band lip cap bottom at 7, 134, 3 x 1, stone 186,176,158 at 0.4, ZIndex 5. Fix commit `14d9edb81`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass34/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round20.py` failed first, then passed; failing first `Ran 21 tests FAILED (failures=21)`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 824 tests OK (skipped=34)`; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing-first baseline: `Ran 21 tests`, `FAILED (failures=21)`.
- Focused pass 34: `Ran 21 tests OK`.
- Focused card suite: `Ran 824 tests OK (skipped=34)`.
- `proof_ledger.py --check`: clean, `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4469 rows`.
- `queue_check.py`: `QUEUE OK`.
- Three BETA/map source pairs (`CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`) byte-identical with `cmp`.

## Owner Play checklist (one real proof is enough)

- [ ] 85. Open the binder and select a card: the reveal mount corners at top left/right and bottom left/right read closed and calm at 320 px, with no gold, glow or tween.
- [ ] 86. Open the companion card and press B to hide it: the back spine upper/lower necks join the spine line to its markers, the back frame top and base rails close the gaps, and the back medallion end caps sit clean on both ends.
- [ ] 87. Look at the card face at 320 px: the band rule caps top/bottom and band lip caps top/bottom sit on the left edge without shine, gold or halo; card art is unchanged; BuilderSans only.

Earlier pass checklists stay as written: pass 33 items 82-84, pass 32 items 79-81, pass 31 items 74-76, pass 30 items 74-78 and earlier.

Pass 34 is closed on the repo side. Pass 35 is next free if briefed. TEST ONLY, 0 Studio Play frames.
