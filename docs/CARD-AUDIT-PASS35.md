# Card look pass 35 - kept card face, detail mount and reveal band caps plus fresh Art inset corners and Description strap caps (TEST ONLY)

Pass 35 follows origin card look pass 34 (`docs/CARD-AUDIT-PASS34.md`) and passes 33, 32, 31 and 30, all kept untouched. Origin moved again while this side worked: its pass 34 overlapped three more of this side's pairs (reveal mount foot-line ends, reveal mount rail caps and reveal foot band caps). This side merged origin at `5db4f9ed1` keeping both sides, kept origin values on every overlapping element, dropped its duplicates, and renumbered its work to the next free pass 35. Fourteen fresh rounds stayed (Title lip caps left/right, Detail mount foot caps left/right, Reveal top band caps left/right, Reveal mount top caps left/right, Name bar caps left/right, Art header caps left/right, Art foot band caps left/right) and six fresh replacement rounds were added (Art inset corners top left/right and bottom left/right, Description strap caps left/right), so pass 35 has 20 fresh rounds.

Every round has a focused test that failed first: all 21 pass 35 tests failed on origin's merged baseline without any pass 35 fixes (`captures/card-audit-pass35/failing-first.log`, `FAILED (failures=21)`); with the 14 kept fixes present, the six new replacement rounds and the guard failed first (`captures/card-audit-pass35/new-failing-first.log`, `FAILED (failures=7)`) before their caps were added. Each round has proof under `captures/card-audit-pass35/round-01..20/`, one `card look pass 35` TEST ONLY ledger row and a short note of what to look for. Kept fixes arrived via merge `5db4f9ed1`; all pass 35 tests/proof and the six new caps are in fix commit `df61ad5ec`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass35/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass35/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Detail mount foot left

- **Fault / gap:** The Detail mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount foot left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass35/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Detail mount foot right

- **Fault / gap:** The Detail mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount foot right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass35/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Reveal top band cap left

- **Fault / gap:** The Reveal top band began at the left with no end cap, leaving the top left corner open.
- **Fix:** Add static Reveal top band cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the left end of the top band.
- **Proof:** `captures/card-audit-pass35/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Reveal top band cap right

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Proof:** `captures/card-audit-pass35/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Reveal mount top cap left

- **Fault / gap:** The Reveal mount top line began at the left with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the left end of the top line.
- **Proof:** `captures/card-audit-pass35/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Reveal mount top cap right

- **Fault / gap:** The Reveal mount top line ended at the right with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the right end of the top line.
- **Proof:** `captures/card-audit-pass35/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Name bar cap left

- **Fault / gap:** The Name bar under the title plate began at the left with no end cap, so the bar read open.
- **Fix:** Add static Name bar cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The small name bar on the card face: a tiny stone cap now closes its left end beside the title plate.
- **Proof:** `captures/card-audit-pass35/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Name bar cap right

- **Fault / gap:** The Name bar under the title plate ended at the right with no end cap, so the bar read open.
- **Fix:** Add static Name bar cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The small name bar on the card face: a tiny stone cap now closes its right end beside the title plate.
- **Proof:** `captures/card-audit-pass35/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Art header cap left

- **Fault / gap:** The Art header band began at the left with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass35/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Art header cap right

- **Fault / gap:** The Art header band ended at the right with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass35/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Art foot band cap left

- **Fault / gap:** The Art foot band began at the left with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass35/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Art foot band cap right

- **Fault / gap:** The Art foot band ended at the right with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass35/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Art inset corner top left (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The art inset met at the top left with an open corner.
- **Fix:** Add static Art inset corner top left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the top left corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass35/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Art inset corner top right (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The art inset met at the top right with an open corner.
- **Fix:** Add static Art inset corner top right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the top right corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass35/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Art inset corner bottom left (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The art inset met at the bottom left with an open corner.
- **Fix:** Add static Art inset corner bottom left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the bottom left corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass35/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Art inset corner bottom right (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The art inset met at the bottom right with an open corner.
- **Fix:** Add static Art inset corner bottom right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the bottom right corner of the artwork inset closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass35/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Description strap cap left (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The description strap had open side edges along its left side.
- **Fix:** Add static Description strap cap left in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the left edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass35/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Description strap cap right (replacement round after origin pass 34 overlaps)

- **Fault / gap:** The description strap had open side edges along its right side.
- **Fix:** Add static Description strap cap right in the card files (BETA and map copies byte-identical). Fix commit `df61ad5ec`.
- **What to look for:** At 320 px, the right edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass35/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass35_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 Title lip caps, R09-R10 Name bar caps, R11-R12 Art header caps, R13-R14 Art foot band caps, R15-R20 Art inset corner and Description strap caps) and `GirlCardsClient.luau` (R03-R04 Detail mount foot caps, R05-R06 Reveal top band caps, R07-R08 Reveal mount top caps), with matching map copies. Origin pass 34 and earlier fixes stay intact.
- **Merge:** origin pass 34 merged keeping both sides at `5db4f9ed1`; origin pass 34 and earlier files, tests, proof, ledger rows and headings untouched.
- **Proof:** 60 files under `captures/card-audit-pass35/round-01..20/` plus `failing-first.log` and `new-failing-first.log`; helper `scripts/test/card_pass35_pin.py`; 20 round tests; shared pass 35 guard.
- **Checks:** focused pass 35 `Ran 21 tests OK`; focused pass 34 `Ran 21 tests OK`; focused card suite `Ran 845 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7999; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4529 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 7999` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 35 additions)

Origin pass 34, pass 33, pass 32, pass 31, pass 30 and earlier checklists stay as written in their docs. Pass 35 adds:

- [ ] 88. Card face at 320 px: Title lip caps left/right (R01-R02), Name bar caps left/right (R09-R10), Art header caps left/right (R11-R12) and Art foot band caps left/right (R13-R14) close their bars with tiny stone caps, with no gap, no clipped art or name, and no thick edge.
- [ ] 89. Card face at 320 px: Art inset corner caps top left/right and bottom left/right (R15-R18) close the four corners of the artwork inset, with no gap, no overlap on the art and no thick edge.
- [ ] 90. Card face at 320 px: Description strap caps left/right (R19-R20) sit as thin stone side edges along the strap, with no overlap on the sentence text and no thick edge.
- [ ] 91. Detail card and full-screen reveal at 320 px: Detail mount foot caps left/right (R03-R04), Reveal top band caps left/right (R05-R06) and Reveal mount top caps left/right (R07-R08) close their ends with no clipped name, no overlap and no thick edge; origin pass 34 corners, rails and bands stay intact.
