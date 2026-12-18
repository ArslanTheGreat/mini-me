# Card look pass 37 - kept title lip, reveal band and description strap caps plus fresh Art bars, sentence rail and detail mount top caps (TEST ONLY)

Pass 37 follows origin card look pass 36 (`docs/CARD-AUDIT-PASS36.md`) and passes 35, 34, 33, 32, 31 and 30, all kept untouched. Origin moved again while this side worked: its pass 36 overlapped four of this side's pairs (Art inset corners became origin Art inner corners; Art header caps became origin Art header ends; Art foot band caps became origin Art foot band ends). This side merged origin at `a9fb5f9b6` keeping both sides, kept origin values on every overlapping element, dropped its duplicates, and renumbered its work to the next free pass 37. Twelve fresh rounds stayed (Title lip caps left/right, Reveal top band caps left/right, Reveal mount top caps left/right, Description strap caps left/right and corners top/bottom left/right) and eight fresh replacement rounds were added (Title accent caps left/right, Sentence plate rail caps top/bottom left/right, Detail mount top caps left/right), so pass 37 has 20 fresh rounds.

Every round has a focused test that failed first: all 21 pass 37 tests failed on origin's merged baseline without any pass 37 fixes (`captures/card-audit-pass37/failing-first.log`, `FAILED (failures=21)`); with the 12 kept fixes present, the eight new replacement rounds and the guard failed first (`captures/card-audit-pass37/new-failing-first.log`, `FAILED (failures=9)`) before their caps were added. Each round has proof under `captures/card-audit-pass37/round-01..20/`, one `card look pass 37` TEST ONLY ledger row and a short note of what to look for. Merge/fix/test/proof commit `a9fb5f9b6`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass37/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass37/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Reveal top band cap left

- **Fault / gap:** The Reveal top band began at the left with no end cap, leaving the top left corner open.
- **Fix:** Add static Reveal top band cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the left end of the top band.
- **Proof:** `captures/card-audit-pass37/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Reveal top band cap right

- **Fault / gap:** The Reveal top band ended at the right with no end cap, leaving the top right corner open.
- **Fix:** Add static Reveal top band cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The top edge of the full-screen reveal mount: a small stone cap now closes the right end of the top band.
- **Proof:** `captures/card-audit-pass37/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Reveal mount top cap left

- **Fault / gap:** The Reveal mount top line began at the left with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the left end of the top line.
- **Proof:** `captures/card-audit-pass37/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Reveal mount top cap right

- **Fault / gap:** The Reveal mount top line ended at the right with no end cap, so the top line read open.
- **Fix:** Add static Reveal mount top cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** The top rim of the full-screen reveal mount: a small stone cap now closes the right end of the top line.
- **Proof:** `captures/card-audit-pass37/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Description strap cap left

- **Fault / gap:** The description strap had open side edges along its left side.
- **Fix:** Add static Description strap cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the left edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass37/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Description strap cap right

- **Fault / gap:** The description strap had open side edges along its right side.
- **Fix:** Add static Description strap cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the right edge of the description strap gets a thin stone side cap, with no overlap on the sentence text.
- **Proof:** `captures/card-audit-pass37/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Description strap corner top left

- **Fault / gap:** The description strap top left corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the top left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Description strap corner top right

- **Fault / gap:** The description strap top right corner stayed open where the top cap and side cap met.
- **Fix:** Add static Description strap corner top right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the top right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Description strap corner bottom left

- **Fault / gap:** The description strap bottom left corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the bottom left corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Description strap corner bottom right

- **Fault / gap:** The description strap bottom right corner stayed open where the bottom cap and side cap met.
- **Fix:** Add static Description strap corner bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the bottom right corner of the description strap closes with a tiny stone corner cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Title accent cap left (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The title accent line stopped at the left with no cap.
- **Fix:** Add static Title accent cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the left end of the title accent line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Title accent cap right (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The title accent line stopped at the right with no cap.
- **Fix:** Add static Title accent cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the right end of the title accent line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Sentence plate rail cap top left (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The sentence plate left rail met the top with an open corner.
- **Fix:** Add static Sentence plate rail cap top left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the top left corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Sentence plate rail cap top right (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The sentence plate right rail met the top with an open corner.
- **Fix:** Add static Sentence plate rail cap top right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the top right corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Sentence plate rail cap bottom left (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The sentence plate left rail met the bottom with an open corner.
- **Fix:** Add static Sentence plate rail cap bottom left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the bottom left corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Sentence plate rail cap bottom right (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The sentence plate right rail met the bottom with an open corner.
- **Fix:** Add static Sentence plate rail cap bottom right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the bottom right corner of the sentence plate rail closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Detail mount top cap left (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The detail mount top line stopped at the left with an open end.
- **Fix:** Add static Detail mount top cap left in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the left end of the detail mount top line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Detail mount top cap right (replacement round after origin pass 36 overlaps)

- **Fault / gap:** The detail mount top line stopped at the right with an open end.
- **Fix:** Add static Detail mount top cap right in the card files (BETA and map copies byte-identical). Merge/fix commit `a9fb5f9b6`.
- **What to look for:** At 320 px, the right end of the detail mount top line closes with a tiny stone cap, no gap and no thick edge.
- **Proof:** `captures/card-audit-pass37/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass37_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 Title lip caps, R07-R12 Description strap caps and corners, R13-R18 Title accent and Sentence plate rail caps) and `GirlCardsClient.luau` (R03-R06 Reveal top band and Reveal mount top caps, R19-R20 Detail mount top caps), with matching map copies. Origin pass 36 and earlier fixes stay intact.
- **Merge:** origin pass 36 merged keeping both sides at `a9fb5f9b6`; origin pass 36 and earlier files, tests, proof, ledger rows and headings untouched.
- **Proof:** 60 files under `captures/card-audit-pass37/round-01..20/` plus `failing-first.log` and `new-failing-first.log`; helper `scripts/test/card_pass37_pin.py`; 20 round tests; shared pass 37 guard.
- **Checks:** focused pass 37 `Ran 21 tests OK`; focused pass 36 `Ran 21 tests OK`; focused card suite `Ran 887 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 8211; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4735 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 8211` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 37 additions)

Origin pass 36, pass 35, pass 34, pass 33, pass 32, pass 31, pass 30 and earlier checklists stay as written in their docs. Pass 37 adds:

- [ ] 94. Card face at 320 px: Title lip caps left/right (R01-R02) and Title accent caps left/right (R13-R14) close their lines with tiny stone caps, with no gap, no clipped name and no thick edge.
- [ ] 95. Card face at 320 px: Sentence plate rail caps top left/right and bottom left/right (R15-R18) close the four corners of the sentence plate rails, with no overlap on the sentence text and no thick edge.
- [ ] 96. Card face at 320 px: Description strap caps left/right (R07-R08) and corner caps top/bottom left/right (R09-R12) sit as thin stone edges and tiny corners, with no overlap on the sentence text and no thick edge.
- [ ] 97. Full-screen reveal and detail mount at 320 px: Reveal top band caps left/right (R03-R04), Reveal mount top caps left/right (R05-R06) and Detail mount top caps left/right (R19-R20) close their ends with no clipped name, no overlap and no thick edge; origin pass 36 art corners, ends and stat plate feet stay intact.
