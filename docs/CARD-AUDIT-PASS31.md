# Card look pass 31 - title lip caps, mount and foot caps, binder rule caps and back shadow corners (TEST ONLY)

Pass 31 follows card look pass 30 (`docs/CARD-AUDIT-PASS30.md`) and origin pass 29 (`docs/CARD-AUDIT-PASS29.md`), with pass 28 kept untouched. It adds 20 fresh fail-first finish rounds in byte-identical BETA and map copies of `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau`; no origin pass was reopened.

Every round has a focused test that failed first: all 21 tests (20 round tests plus the shared pass 31 guard) failed on the old source (`captures/card-audit-pass31/failing-first.log`). Each round records proof under `captures/card-audit-pass31/round-01..20/`, one `card look pass 31` TEST ONLY ledger row and a short note of what to look for. Fix commit `bd1504b7d`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Title lip cap left

- **Fault / gap:** The Title lip stopped short of the left title post, leaving an open notch at the left end.
- **Fix:** Add static Title lip cap left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The small card face at the top of a card: the left end of the title lip now meets the left post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass31/round-01/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round01.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Title lip cap right

- **Fault / gap:** The Title lip stopped short of the right title post, leaving an open notch at the right end.
- **Fix:** Add static Title lip cap right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The small card face at the top of a card: the right end of the title lip now meets the right post with a tiny stone cap.
- **Proof:** `captures/card-audit-pass31/round-02/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round02.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Edge mount lip left

- **Fault / gap:** The Edge mount lip ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Edge mount lip left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The party edge card mount: a small stone block now closes the left top corner beside the lip.
- **Proof:** `captures/card-audit-pass31/round-03/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round03.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Edge mount lip right

- **Fault / gap:** The Edge mount lip ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Edge mount lip right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The party edge card mount: a small stone block now closes the right top corner beside the lip.
- **Proof:** `captures/card-audit-pass31/round-04/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round04.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Mount lip left

- **Fault / gap:** The Mount lip ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Mount lip left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** Each card mount in the collection grid: a small stone block now closes the left top corner beside the lip.
- **Proof:** `captures/card-audit-pass31/round-05/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round05.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Mount lip right

- **Fault / gap:** The Mount lip ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Mount lip right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** Each card mount in the collection grid: a small stone block now closes the right top corner beside the lip.
- **Proof:** `captures/card-audit-pass31/round-06/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round06.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Detail mount rail left

- **Fault / gap:** The Detail mount rail ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount rail left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The detail card mount: a small stone end cap now closes the left end of the inner top rail.
- **Proof:** `captures/card-audit-pass31/round-07/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round07.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Detail mount rail right

- **Fault / gap:** The Detail mount rail ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount rail right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The detail card mount: a small stone end cap now closes the right end of the inner top rail.
- **Proof:** `captures/card-audit-pass31/round-08/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round08.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Binder rule left

- **Fault / gap:** The Binder rule ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Binder rule left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The collection heading area: a small stone cap now closes the left end of the thin rule under the heading.
- **Proof:** `captures/card-audit-pass31/round-09/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round09.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Binder rule right

- **Fault / gap:** The Binder rule ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Binder rule right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The collection heading area: a small stone cap now closes the right end of the thin rule under the heading.
- **Proof:** `captures/card-audit-pass31/round-10/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round10.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Edge mount foot left

- **Fault / gap:** The Edge mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Edge mount foot left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the party edge card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-11/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round11.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Edge mount foot right

- **Fault / gap:** The Edge mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Edge mount foot right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the party edge card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-12/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round12.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail mount foot left

- **Fault / gap:** The Detail mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Detail mount foot left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-13/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round13.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail mount foot right

- **Fault / gap:** The Detail mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Detail mount foot right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the detail card mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-14/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round14.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal mount foot left

- **Fault / gap:** The Reveal mount foot ended flat on the left with no end cap, so the left end read open.
- **Fix:** Add static Reveal mount foot left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the left end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-15/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round15.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal mount foot right

- **Fault / gap:** The Reveal mount foot ended flat on the right with no end cap, so the right end read open.
- **Fix:** Add static Reveal mount foot right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom of the full-screen reveal mount: a small stone cap now closes the right end of the thin foot line.
- **Proof:** `captures/card-audit-pass31/round-16/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round16.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Back shadow corner top left

- **Fault / gap:** The card back shadow rails left the top left corner open with no corner block.
- **Fix:** Add static Back shadow corner top left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The top left corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass31/round-17/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round17.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Back shadow corner top right

- **Fault / gap:** The card back shadow rails left the top right corner open with no corner block.
- **Fix:** Add static Back shadow corner top right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The top right corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass31/round-18/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round18.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Back shadow corner bottom left

- **Fault / gap:** The card back shadow rails left the bottom left corner open with no corner block.
- **Fix:** Add static Back shadow corner bottom left in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom left corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass31/round-19/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round19.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Back shadow corner bottom right

- **Fault / gap:** The card back shadow rails left the bottom right corner open with no corner block.
- **Fix:** Add static Back shadow corner bottom right in the card files (BETA and map copies byte-identical). Fix commit `bd1504b7d`.
- **What to look for:** The bottom right corner of the card back shadow: a small stone corner block now joins the shadow rails.
- **Proof:** `captures/card-audit-pass31/round-20/` has synthetic before and after SVG mockups (NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass31_round20.py` failed first, then passed; `cmp` clean for all three card pairs.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Files:** `CardArt.luau` (R01-R02 title lip caps), `GirlCardsClient.luau` (R03-R16 edge, mount, detail mount, binder rule and foot-line caps), `GirlCompanions.luau` (R17-R20 back shadow corners), with matching map copies.
- **Proof:** 60 files under `captures/card-audit-pass31/round-01..20/` plus `failing-first.log`; helper `scripts/test/card_pass31_pin.py`; 20 round tests; shared pass 31 guard. All 21 tests failed first on the old source and pass after the fixes.
- **Checks:** focused pass 31 `Ran 21 tests OK`; focused pass 30, 29 and 28 `Ran 21 tests OK` each; focused card suite `Ran 760 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7679; all three card BETA/map pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4215 rows`); `queue_check.py` `QUEUE OK`; `test_queue_check` 8 OK; board heading test OK; `maintain.py --check --tests 7679` consistent. Cloud tests only; full suite not required for this pass.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (pass 30 and earlier kept, plus pass 31 additions)

Pass 30 items 74-78 stay as written in `docs/CARD-AUDIT-PASS30.md`; origin pass 29 items 71-73 stay as written in `docs/CARD-AUDIT-PASS29.md`; pass 28 items 66-70 stay as written in `docs/CARD-AUDIT-PASS28.md`; earlier checklists stay as written. Pass 31 adds:

79. Card face at 320 px: on a small card face, Title lip caps left and right (R01-R02) close the two ends of the title lip with tiny stone caps, with no gap and no thick edge.
80. Party edge and card grid mounts at 320 px: Edge mount lip caps left and right (R03-R04), Mount lip caps left and right (R05-R06), Edge mount foot caps left and right (R11-R12) and Binder rule caps left and right (R09-R10) sit quiet, with no clipped cards and no double thick border.
81. Detail and reveal mounts at 320 px: Detail mount rail caps left and right (R07-R08), Detail mount foot caps left and right (R13-R14) and Reveal mount foot caps left and right (R15-R16) close the rail and foot line ends with no overlap and no thick edge.
82. Companion card backs at 320 px: Back shadow corners top left, top right, bottom left and bottom right (R17-R20) join the shadow rails to top and base as small stone corners; no shadow smudge, no clipped card back, companion stays shown by default with B.
