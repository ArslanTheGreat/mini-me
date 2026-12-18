# Card look pass 32 - title lip caps, mount and foot caps, back shadow corners, and Mount foot cap replacements (TEST ONLY)

Pass 32 follows origin card look pass 31 (`docs/CARD-AUDIT-PASS31.md`) and pass 30 (`docs/CARD-AUDIT-PASS30.md`), with pass 29 and 28 kept untouched. Origin closed card look pass 31 while this side worked. Origin pass 31 included `Binder rule cap left` and `Binder rule cap right` (its rounds 11 and 12), which overlapped the two binder cap rounds from this side. Origin pass 31 and its files, tests, proof, ledger rows and headings were kept untouched. This side merged origin at `cb096f13d`, dropped its duplicate binder cap fix in favor of origin's 1 x 3 caps, and renumbered its work to pass 32. Two fresh replacement rounds (Mount foot cap left and right, R09 and R10) took the binder slot, so pass 32 has 20 rounds: 18 kept finish rounds plus 2 fresh replacements.

Every round has a focused test that failed first: all 21 pass 32 tests (20 round tests plus the shared pass 32 guard) failed on the merged baseline without these 18 carry-over fixes and 2 replacements (`captures/card-audit-pass32/failing-first.log`); the 2 fresh replacement rounds also failed 2 of 2 on the merged tree before their caps were added (`captures/card-audit-pass32/replacement-failing-first.log`). Each round records proof under `captures/card-audit-pass32/round-01..20/`, one `card look pass 32` TEST ONLY ledger row and a short note of what to look for. Carried fixes are in merge `cb096f13d`; the two Mount foot caps and all pass 32 tests/proof are in fix commit `16457a9c5`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass32/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass32/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Edge mount lip left

- **Fault / gap:** The Edge mount lip ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Edge mount lip left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The party edge card mount: a small stone block now closes the left top corner beside the lip.
- **Proof:** `captures/card-audit-pass32/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Edge mount lip right

- **Fault / gap:** The Edge mount lip ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Edge mount lip right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The party edge card mount: a small stone block now closes the right top corner beside the lip.
- **Proof:** `captures/card-audit-pass32/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Mount lip left

- **Fault / gap:** The Mount lip ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Mount lip left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** Each card mount in the collection grid: a small stone block now closes the left top corner beside the lip.
- **Proof:** `captures/card-audit-pass32/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Mount lip right

- **Fault / gap:** The Mount lip ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Mount lip right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** Each card mount in the collection grid: a small stone block now closes the right top corner beside the lip.
- **Proof:** `captures/card-audit-pass32/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Detail mount rail left

- **Fault / gap:** The Detail mount rail ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount rail left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The detail card mount: a small stone end cap now closes the left end of the inner top rail.
- **Proof:** `captures/card-audit-pass32/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Detail mount rail right

- **Fault / gap:** The Detail mount rail ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount rail right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The detail card mount: a small stone end cap now closes the right end of the inner top rail.
- **Proof:** `captures/card-audit-pass32/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Mount foot cap left (replacement round after origin pass 31 overlapped binder rule caps)

- **Fault / gap:** The Mount foot line stopped short of the left side with no end cap, so the foot line read open.
- **Fix:** Add static Mount foot cap left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of each card mount in the collection grid: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Mount foot cap right (replacement round after origin pass 31 overlapped binder rule caps)

- **Fault / gap:** The Mount foot line stopped short of the right side with no end cap, so the foot line read open.
- **Fix:** Add static Mount foot cap right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of each card mount in the collection grid: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Edge mount foot left

- **Fault / gap:** The Edge mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Edge mount foot left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the party edge card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Edge mount foot right

- **Fault / gap:** The Edge mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Edge mount foot right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the party edge card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail mount foot left

- **Fault / gap:** The Detail mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount foot left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail mount foot right

- **Fault / gap:** The Detail mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount foot right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal mount foot left

- **Fault / gap:** The Reveal mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Reveal mount foot left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal mount foot right

- **Fault / gap:** The Reveal mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Reveal mount foot right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass32/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Back shadow corner top left

- **Fault / gap:** The card back shadow rails left the top left corner open with no corner block.
- **Fix:** Add static Back shadow corner top left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The top left corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass32/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Back shadow corner top right

- **Fault / gap:** The card back shadow rails left the top right corner open with no corner block.
- **Fix:** Add static Back shadow corner top right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The top right corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass32/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Back shadow corner bottom left

- **Fault / gap:** The card back shadow rails left the bottom left corner open with no corner block.
- **Fix:** Add static Back shadow corner bottom left in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom left corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass32/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Back shadow corner bottom right

- **Fault / gap:** The card back shadow rails left the bottom right corner open with no corner block.
- **Fix:** Add static Back shadow corner bottom right in the card files (BETA and map copies byte-identical). Fix commit `16457a9c5`.
- **What to look for:** The bottom right corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass32/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass32_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 title lip caps), `GirlCardsClient.luau` (R03-R16 edge, mount, detail mount and foot-line caps plus R09-R10 Mount foot caps), `GirlCompanions.luau` (R17-R20 back shadow corners), with matching map copies. Origin pass 31 binder rule caps (1 x 3) are kept; this side's duplicate 3 x 3 binder caps were dropped.
- **Merge:** origin pass 31 and NPC pass 30 merged keeping both sides at `cb096f13d`; origin pass 31 files, tests, proof, ledger rows and board headings stay untouched.
- **Proof:** 60 files under `captures/card-audit-pass32/round-01..20/` plus `failing-first.log` and `replacement-failing-first.log`; helper `scripts/test/card_pass32_pin.py`; 20 round tests; shared pass 32 guard.
- **Checks:** focused pass 32 `Ran 21 tests OK`; focused pass 31 `Ran 22 tests OK` (21 round tests plus companion overlap test); focused pass 30/29/28 `Ran 21 tests OK` each; focused card suite `Ran 782 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7701; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4236 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 7701` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (earlier passes kept, plus pass 32 additions)

Origin pass 31 items 74-76 stay as written in `docs/CARD-AUDIT-PASS31.md`; pass 30 items 74-78 stay as written in `docs/CARD-AUDIT-PASS30.md`; origin pass 29 items 71-73 stay as written in `docs/CARD-AUDIT-PASS29.md`; pass 28 and earlier checklists stay as written. Pass 32 adds:

79. Card face at 320 px: Title lip caps left and right (R01-R02) close the two ends of the title lip with tiny stone caps, with no gap and no thick edge.
80. Party edge and card grid mounts at 320 px: Edge mount lip caps left and right (R03-R04), Mount lip caps left and right (R05-R06), Edge mount foot caps left and right (R11-R12) and Mount foot caps left and right replacement caps (R09-R10) sit quiet, with no clipped cards, no double thick border and no overlap with origin pass 31 mount corners.
81. Detail and reveal mounts at 320 px: Detail mount rail caps left and right (R07-R08), Detail mount foot caps left and right (R13-R14) and Reveal mount foot caps left and right (R15-R16) close the rail and foot line ends with no overlap and no thick edge.
82. Companion card backs at 320 px: Back shadow corners top left, top right, bottom left and bottom right (R17-R20) join the shadow rails to top and base as small stone corners; no shadow smudge, no clipped card back, companion stays shown by default with B; origin pass 31 companion offsets stay clear of the beam board.
