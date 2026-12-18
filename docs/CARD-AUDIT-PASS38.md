# Card look pass 38 - kept reveal band, description strap, sentence plate and detail mount caps plus fresh stat and tier ink rail top caps (TEST ONLY)

Pass 38 follows origin card look pass 37 (`docs/CARD-AUDIT-PASS37.md`) and passes 36, 35, 34, 33, 32, 31 and 30, all kept untouched. Origin moved again while this side worked: its pass 37 overlapped this side's Title lip caps and Title accent caps (origin closed Title lip caps, Title accent caps, Title rule/base/edge caps, Art top/floor ends, bond band ends and mount base caps). This side merged origin at `9917e3f14` keeping both sides, kept origin values on every overlapping element, dropped its duplicates, and renumbered its work to the next free pass 38. Sixteen fresh rounds stayed (Reveal top band caps left/right, Reveal mount top caps left/right, Description strap caps left/right and corners top/bottom left/right, Sentence plate rail caps top/bottom left/right, Detail mount top caps left/right) and four fresh replacement rounds were added (Stat plate rail cap top left/right, Tier ink plate rail cap top left/right), so pass 38 has 20 fresh rounds.

Every round has a focused test that failed first: all 21 pass 38 tests failed on origin's merged baseline without any pass 38 fixes (`captures/card-audit-pass38/failing-first.log`, `FAILED (failures=21)`); with the 16 kept fixes present, the four new replacement rounds and the guard failed first (`captures/card-audit-pass38/new-failing-first.log`, `FAILED (failures=5)`) before their caps were added. Each round has proof under `captures/card-audit-pass38/round-01..20/`, one `card look pass 38` TEST ONLY ledger row and a short note of what to look for. Merge/fix/test/proof commit `9917e3f14`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Reveal top band cap left

- **Fault / gap:** The Reveal top band began at the left with no end cap, leaving the top left corner open.
- **Fix:** Add static Reveal top band cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the left end of the top band.
- **Proof:** `captures/card-audit-pass38/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Reveal top band cap right

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Proof:** `captures/card-audit-pass38/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Reveal mount top cap left

- **Fault / gap:** The Reveal mount top line began at the left with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the left end of the top line.
- **Proof:** `captures/card-audit-pass38/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Reveal mount top cap right

- **Fault / gap:** The Reveal mount top line ended at the right with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the right end of the top line.
- **Proof:** `captures/card-audit-pass38/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Description strap cap left

- **Fault / gap:** The description strap had open side edges along its left side.
- **Fix:** Add static Description strap cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the left edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass38/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Description strap cap right

- **Fault / gap:** The description strap had open side edges along its right side.
- **Fix:** Add static Description strap cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the right edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass38/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Description strap corner top left

- **Fault / gap:** The description strap top left corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Description strap corner top right

- **Fault / gap:** The description strap top right corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Description strap corner bottom left

- **Fault / gap:** The description strap bottom left corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the bottom left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Description strap corner bottom right

- **Fault / gap:** The description strap bottom right corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the bottom right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Sentence plate rail cap top left

- **Fault / gap:** The sentence plate left rail met the top with an open corner.
- **Fix:** Add static Sentence plate rail cap top left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top left corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Sentence plate rail cap top right

- **Fault / gap:** The sentence plate right rail met the top with an open corner.
- **Fix:** Add static Sentence plate rail cap top right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top right corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Sentence plate rail cap bottom left

- **Fault / gap:** The sentence plate left rail met the bottom with an open corner.
- **Fix:** Add static Sentence plate rail cap bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the bottom left corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Sentence plate rail cap bottom right

- **Fault / gap:** The sentence plate right rail met the bottom with an open corner.
- **Fix:** Add static Sentence plate rail cap bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the bottom right corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail mount top cap left

- **Fault / gap:** The detail mount top line stopped at the left with an open end.
- **Fix:** Add static Detail mount top cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the left end of the detail mount top line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Detail mount top cap right

- **Fault / gap:** The detail mount top line stopped at the right with an open end.
- **Fix:** Add static Detail mount top cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the right end of the detail mount top line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Stat plate rail cap top left (replacement round after origin pass 37 overlaps)

- **Fault / gap:** The stat plate rail met the top with an open corner.
- **Fix:** Add static Stat plate rail cap top left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top left corner of the stat plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Stat plate rail cap top right (replacement round after origin pass 37 overlaps)

- **Fault / gap:** The stat plate rail met the top with an open corner.
- **Fix:** Add static Stat plate rail cap top right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top right corner of the stat plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Tier ink plate rail cap top left (replacement round after origin pass 37 overlaps)

- **Fault / gap:** The tier ink plate rail met the top with an open corner.
- **Fix:** Add static Tier ink plate rail cap top left in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top left corner of the tier ink plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Tier ink plate rail cap top right (replacement round after origin pass 37 overlaps)

- **Fault / gap:** The tier ink plate rail met the top with an open corner.
- **Fix:** Add static Tier ink plate rail cap top right in the card files (BETA and map copies byte-identical). Merge/fix commit `9917e3f14`.
- **What to look for:** At 320 px, the top right corner of the tier ink plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass38/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass38_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R05-R20 Description strap caps and corners, Sentence plate rail caps, Stat plate rail top caps and Tier ink plate rail top caps) and `GirlCardsClient.luau` (R01-R04 Reveal top band and Reveal mount top caps, R15-R16 Detail mount top caps), with matching map copies. Origin pass 37 and earlier fixes stay intact.
- **Merge:** origin pass 37 merged keeping both sides at `9917e3f14`; origin pass 37 and earlier files, tests, proof, ledger rows and headings untouched.
- **Proof:** 60 files under `captures/card-audit-pass38/round-01..20/` plus `failing-first.log` and `new-failing-first.log`; helper `scripts/test/card_pass38_pin.py`; 20 round tests; shared pass 38 guard.
- **Checks:** focused pass 38 `Ran 21 tests OK`; focused pass 37 `Ran 21 tests OK`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 908 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 8327; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4848 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 8327` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 38 additions)

Origin pass 37, pass 36, pass 35, pass 34, pass 33, pass 32, pass 31, pass 30 and earlier checklists stay as written in their docs. Pass 38 adds:

- [ ] 97. Card face at 320 px: Sentence plate rail caps top left/right and bottom left/right (R11-R14) close the four corners of the sentence plate rails, with no overlap on the sentence text and no thick edge.
- [ ] 98. Card face at 320 px: Description strap caps left/right (R05-R06) and corner caps top/bottom left/right (R07-R10) sit as thin stone edges and tiny corners, with no overlap on the sentence text and no thick edge.
- [ ] 99. Card face at 320 px: Stat plate rail top caps left/right (R17-R18) and Tier ink plate rail top caps left/right (R19-R20) close the top of those mini plates with tiny stone caps, with no gap and no thick edge.
- [ ] 100. Full-screen reveal and detail mount at 320 px: Reveal top band caps left/right (R01-R02), Reveal mount top caps left/right (R03-R04) and Detail mount top caps left/right (R15-R16) close their ends with no clipped name, no overlap and no thick edge; origin pass 37 title, art and mount base finishes stay intact.
