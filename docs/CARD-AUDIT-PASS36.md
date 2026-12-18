# Card look pass 36 - kept title lip, reveal band and card face caps plus fresh Art inset corners and Description strap corners (TEST ONLY)

Pass 36 follows origin card look pass 35 (`docs/CARD-AUDIT-PASS35.md`) and passes 34, 33, 32, 31 and 30, all kept untouched. Origin moved again while this side worked: its pass 35 overlapped two of this side's pairs (Detail mount foot caps became origin Detail mount foot line ends; Name bar caps became origin Name bar ends). This side merged origin at `f8e8e6245` keeping both sides, kept origin values on every overlapping element, dropped its duplicates, and renumbered its work to the next free pass 36. Sixteen fresh rounds stayed (Title lip caps left/right, Reveal top band caps left/right, Reveal mount top caps left/right, Art header caps left/right, Art foot band caps left/right, Art inset corners top/bottom left/right, Description strap caps left/right) and four fresh replacement rounds were added (Description strap corners top/bottom left/right), so pass 36 has 20 fresh rounds.

Every round has a focused test that failed first: all 21 pass 36 tests failed on origin's merged baseline without any pass 36 fixes (`captures/card-audit-pass36/failing-first.log`, `FAILED (failures=21)`); with the 16 kept fixes present, the four new replacement rounds and the guard failed first (`captures/card-audit-pass36/new-failing-first.log`, `FAILED (failures=5)`) before their corners were added. Each round has proof under `captures/card-audit-pass36/round-01..20/`, one `card look pass 36` TEST ONLY ledger row and a short note of what to look for. Merge/fix/test/proof commit `f8e8e6245`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass36/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass36/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Reveal top band cap left

- **Fault / gap:** The Reveal top band began at the left with no end cap, leaving the top left corner open.
- **Fix:** Add static Reveal top band cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the left end of the top band.
- **Proof:** `captures/card-audit-pass36/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Reveal top band cap right

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Proof:** `captures/card-audit-pass36/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Reveal mount top cap left

- **Fault / gap:** The Reveal mount top line began at the left with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the left end of the top line.
- **Proof:** `captures/card-audit-pass36/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Reveal mount top cap right

- **Fault / gap:** The Reveal mount top line ended at the right with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the right end of the top line.
- **Proof:** `captures/card-audit-pass36/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Art header cap left

- **Fault / gap:** The Art header band began at the left with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass36/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Art header cap right

- **Fault / gap:** The Art header band ended at the right with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass36/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Art foot band cap left

- **Fault / gap:** The Art foot band began at the left with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass36/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Art foot band cap right

- **Fault / gap:** The Art foot band ended at the right with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass36/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Art inset corner top left

- **Fault / gap:** The art inset met at the top left with an open corner.
- **Fix:** Add static Art inset corner top left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the top left corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Art inset corner top right

- **Fault / gap:** The art inset met at the top right with an open corner.
- **Fix:** Add static Art inset corner top right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the top right corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Art inset corner bottom left

- **Fault / gap:** The art inset met at the bottom left with an open corner.
- **Fix:** Add static Art inset corner bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the bottom left corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Art inset corner bottom right

- **Fault / gap:** The art inset met at the bottom right with an open corner.
- **Fix:** Add static Art inset corner bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the bottom right corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Description strap cap left

- **Fault / gap:** The description strap had open side edges along its left side.
- **Fix:** Add static Description strap cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the left edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass36/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Description strap cap right

- **Fault / gap:** The description strap had open side edges along its right side.
- **Fix:** Add static Description strap cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the right edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass36/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Description strap corner top left (replacement round after origin pass 35 overlaps)

- **Fault / gap:** The description strap top left corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the top left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Description strap corner top right (replacement round after origin pass 35 overlaps)

- **Fault / gap:** The description strap top right corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the top right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Description strap corner bottom left (replacement round after origin pass 35 overlaps)

- **Fault / gap:** The description strap bottom left corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the bottom left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Description strap corner bottom right (replacement round after origin pass 35 overlaps)

- **Fault / gap:** The description strap bottom right corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `f8e8e6245`.
- **What to look for:** At 320 px, the bottom right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass36/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass36_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 Title lip caps, R07-R08 Art header caps, R07-R14 Art foot band caps, R11-R14 Art inset corner caps, R15-R20 Description strap caps and corners) and `GirlCardsClient.luau` (R03-R06 Reveal top band caps, R05-R08 Reveal mount top caps), with matching map copies. Origin pass 35 and earlier fixes stay intact.
- **Merge:** origin pass 35 merged keeping both sides at `f8e8e6245`; origin pass 35 and earlier files, tests, proof, ledger rows and headings untouched.
- **Proof:** 60 files under `captures/card-audit-pass36/round-01..20/` plus `failing-first.log` and `new-failing-first.log`; helper `scripts/test/card_pass36_pin.py`; 20 round tests; shared pass 36 guard.
- **Checks:** focused pass 36 `Ran 21 tests OK`; focused pass 35 `Ran 21 tests OK`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 866 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 8095; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4622 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 8095` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 36 additions)

Origin pass 35, pass 34, pass 33, pass 32, pass 31, pass 30 and earlier checklists stay as written in their docs. Pass 36 adds:

- [ ] 91. Card face at 320 px: Title lip caps left/right (R01-R02), Art header caps left/right (R07-R08) and Art foot band caps left/right (R09-R10) close their bars with tiny stone caps, with no gap, no clipped art or name, and no thick edge.
- [ ] 92. Card face at 320 px: Art inset corner caps top left/right and bottom left/right (R11-R14) close the four corners of the artwork inset, with no gap, no overlap on the art and no thick edge.
- [ ] 93. Card face at 320 px: Description strap caps left/right (R15-R16) and corner caps top/bottom left/right (R17-R20) sit as thin stone edges and tiny corners, with no overlap on the sentence text and no thick edge.
- [ ] 94. Full-screen reveal at 320 px: Reveal top band caps left/right (R03-R04) and Reveal mount top caps left/right (R05-R06) close their ends with no clipped name, no overlap and no thick edge; origin pass 35 detail mount foot line ends, name bar ends and reveal caps stay intact.
