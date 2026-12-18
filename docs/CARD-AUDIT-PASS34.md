# Card look pass 34 - kept title lip, detail mount foot and reveal mount foot caps, plus 14 fresh reveal and card face caps (TEST ONLY)

Pass 34 follows origin card look pass 33 (`docs/CARD-AUDIT-PASS33.md`) and passes 32, 31 and 30, all kept untouched. Origin moved while this side worked: it closed card look pass 32 (which overlapped edge mount lip caps, detail mount rail caps and mount lip caps) and pass 33 (which overlapped edge/mount foot ends and back shadow corners). This side merged origin at `c10f4f107` keeping both sides, kept origin values on every overlapping element, and renumbered its work to the next free pass 34. Six of this side's rounds stayed fresh (title lip caps left/right, detail mount foot caps left/right, reveal mount foot caps left/right); 14 fresh replacement rounds were added (reveal mount rail caps, reveal top band caps, reveal foot band caps, reveal mount top caps, name bar caps, art header caps, art foot band caps), so pass 34 has 20 fresh rounds.

Every round has a focused test that failed first: all 21 pass 34 tests (20 round tests plus the shared pass 34 guard) failed on the merged baseline without these fixes (`captures/card-audit-pass34/failing-first.log`); on the merged tree with the 6 kept fixes, the 14 new replacement rounds failed first (`captures/card-audit-pass34/replacement-failing-first.log`, 15 failures including the guard) before their caps were added. Each round records proof under `captures/card-audit-pass34/round-01..20/`, one `card look pass 34` TEST ONLY ledger row and a short note of what to look for. Kept fixes arrived via merge `c10f4f107`; all pass 34 tests/proof and the 14 new caps are in fix commit `a920d90e0`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass34/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass34/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Detail mount foot left

- **Fault / gap:** The Detail mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount foot left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass34/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Detail mount foot right

- **Fault / gap:** The Detail mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount foot right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass34/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Reveal mount foot left

- **Fault / gap:** The Reveal mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Reveal mount foot left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass34/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Reveal mount foot right

- **Fault / gap:** The Reveal mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Reveal mount foot right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass34/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Reveal mount rail cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal mount top rail ended flat on the left with no end cap, so the rail read open beside the card.
- **Fix:** Add static Reveal mount rail cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The full-screen reveal mount: a small stone end cap now closes the left end of the inner top rail.
- **Proof:** `captures/card-audit-pass34/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Reveal mount rail cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal mount top rail ended flat on the right with no end cap, so the rail read open beside the card.
- **Fix:** Add static Reveal mount rail cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The full-screen reveal mount: a small stone end cap now closes the right end of the inner top rail.
- **Proof:** `captures/card-audit-pass34/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Reveal top band cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal top band began at the left with no end cap, leaving the top left corner open.
- **Fix:** Add static Reveal top band cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the left end of the top band.
- **Proof:** `captures/card-audit-pass34/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Reveal top band cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Proof:** `captures/card-audit-pass34/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Reveal foot band cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal foot band began at the left with no end cap, leaving the foot band end open.
- **Fix:** Add static Reveal foot band cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom edge of the full-screen reveal mount: a small stone cap now closes the left end of the foot band.
- **Proof:** `captures/card-audit-pass34/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal foot band cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal foot band ended at the right with no end cap, leaving the foot band end open.
- **Fix:** Add static Reveal foot band cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom edge of the full-screen reveal mount: a small stone cap now closes the right end of the foot band.
- **Proof:** `captures/card-audit-pass34/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal mount top cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal mount top line began at the left with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the left end of the top line.
- **Proof:** `captures/card-audit-pass34/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Reveal mount top cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Reveal mount top line ended at the right with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the right end of the top line.
- **Proof:** `captures/card-audit-pass34/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Name bar cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Name bar under the title plate began at the left with no end cap, so the bar read open.
- **Fix:** Add static Name bar cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The small name bar on the card face: a tiny stone cap now closes its left end beside the title plate.
- **Proof:** `captures/card-audit-pass34/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Name bar cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Name bar under the title plate ended at the right with no end cap, so the bar read open.
- **Fix:** Add static Name bar cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The small name bar on the card face: a tiny stone cap now closes its right end beside the title plate.
- **Proof:** `captures/card-audit-pass34/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Art header cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Art header band began at the left with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass34/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Art header cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Art header band ended at the right with no end cap, so the band read open above the art.
- **Fix:** Add static Art header cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The top band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass34/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Art foot band cap left (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Art foot band began at the left with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap left in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its left end.
- **Proof:** `captures/card-audit-pass34/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Art foot band cap right (replacement round after origin pass 32 and 33 overlaps)

- **Fault / gap:** The Art foot band ended at the right with no end cap, so the band read open below the art.
- **Fix:** Add static Art foot band cap right in the card files (BETA and map copies byte-identical). Fix commit `a920d90e0`.
- **What to look for:** The bottom band of the card art window: a tiny stone cap now closes its right end.
- **Proof:** `captures/card-audit-pass34/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass34_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 title lip caps, R15-R20 name bar, art header and art foot band caps) and `GirlCardsClient.luau` (R03-R06 detail mount foot and reveal mount foot caps, R07-R14 reveal mount rail, top band, foot band and mount top caps), with matching map copies. Origin pass 31/32/33 and pass 30 fixes stay intact.
- **Merge:** origin passes 32 and 33 merged keeping both sides at `c10f4f107`; origin pass 31/32/33 files, tests, proof, ledger rows and headings untouched.
- **Proof:** 60 files under `captures/card-audit-pass34/round-01..20/` plus `failing-first.log` and `replacement-failing-first.log`; helper `scripts/test/card_pass34_pin.py`; 20 round tests; shared pass 34 guard.
- **Checks:** focused pass 34 `Ran 21 tests OK`; focused pass 31/32/33 `Ran 21 tests OK` each; companion overlap test 1 OK; focused card suite `Ran 824 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7903; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4436 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 7903` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 34 additions)

Origin pass 33, pass 32, pass 31, pass 30, origin pass 29, pass 28 and earlier checklists stay as written in their docs. Pass 34 adds:

85. Card face at 320 px: Title lip caps left and right (R01-R02), Name bar caps left and right (R15-R16), Art header caps left and right (R17-R18) and Art foot band caps left and right (R19-R20) close their bars with tiny stone caps, with no gap, no clipped art or name, and no thick edge.
86. Detail mount at 320 px: Detail mount foot caps left and right (R03-R04) close both ends of the thin foot line under the detail card, with no overlap and no thick edge.
87. Full-screen reveal at 320 px: Reveal mount foot caps left and right (R05-R06), Reveal mount rail caps left and right (R07-R08), Reveal top band caps left and right (R09-R10), Reveal foot band caps left and right (R11-R12) and Reveal mount top caps left and right (R13-R14) close their rail, top and foot ends with no clipped name, no overlap and no thick edge.
88. Companion and board at spawn: origin pass 32/33 companion offsets and back shadow corners stay intact; the companion card sits lower right, does not cover the FOLLOW THE BEAMS board, and still hides with B.
