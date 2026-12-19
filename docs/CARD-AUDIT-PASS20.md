# Card look pass 20 - card face, tap page, edge, detail, reveal and companion back finish and odd-data guards (TEST ONLY)

Pass 20 follows pass 19 (`docs/CARD-AUDIT-PASS19.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass20/`, adds one `card look pass 20` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 20 brief: finish the static frame depth on the name plate, art window, ability pill, detail mount, party edge mounts, binder mounts, reveal line plate and companion back, then close odd-data gaps around reveal play ids, collection lookup keys, reveal chip fallback text and party edge ids. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Name plate top inner line

- **Fault / gap:** The name plate had a dark inner plate but no quiet top inner line, so the name block read flat at 320 px.
- **Fix:** Add a static 1 px stone Name plate top line at x 10, y 10, 76 wide, 186, 176, 158 at 0.65, ZIndex 4. Fix commit `3c4bb2249`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Name plate base inner line

- **Fault / gap:** The name plate had no dark inner base line, so the name block merged into the title rule at 320 px.
- **Fix:** Add a static 1 px dark Name plate base line at x 10, y 34, 76 wide, 23, 19, 16 at 0.5, ZIndex 4. Fix commit `d91ce2803`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Art inset left rail

- **Fault / gap:** The art inset had an edge stroke but no quiet left inner rail, so the picture frame read open on the left.
- **Fix:** Add a static 1 px stone Art inset left rail inside the art window at x 3, y 3, 1 by 44, FRAME_RIM at 0.6, ZIndex 4. Fix commit `bd243a597`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Art inset right rail

- **Fault / gap:** The art inset had a left rail but no right rail, so the picture window read unbalanced at 320 px.
- **Fix:** Add a static 1 px stone Art inset right rail inside the art window at x 80, y 3, 1 by 44, FRAME_RIM at 0.65, ZIndex 4. Fix commit `d3cd9c815`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Ability pill base line

- **Fault / gap:** The tap page ability pill had a top highlight but no dark inner base line, so the pill looked soft at 320 px.
- **Fix:** Add a static dark Page pill base line inside the ability pill at scale 0.05, 0.80 size 0.9 by 0.12, FRAME_INK at 0.55, ZIndex 4. Fix commit `ba31cdf19`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Detail mount top lip

- **Fault / gap:** The detail card mount had a thin 1 px top mark only, so its top edge read weaker than the bold binder mounts.
- **Fix:** Add a static 2 px stone Detail mount lip at the top inside the detail mount, 186, 176, 158 at 0.45, ZIndex 38. Fix commit `3c2d0371c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Detail mount bottom foot

- **Fault / gap:** The detail card mount had a thin 1 px base line only, so its lower edge stayed muddy at 320 px.
- **Fix:** Add a static 2 px dark Detail mount foot at the bottom inside the detail mount, 23, 19, 16 at 0.15, ZIndex 38. Fix commit `c57a6448a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Party edge mount left rail

- **Fault / gap:** The party edge mount had top and foot bands but no side rails, so its left edge read open against the dark HUD.
- **Fix:** Add a static 1 px stone Edge mount side left rail inside each edge mount, 186, 176, 158 at 0.7, ZIndex 1. Fix commit `e78b642f5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Party edge mount right rail

- **Fault / gap:** The party edge mount had a left rail but no right rail, so the right edge read open and unbalanced.
- **Fix:** Add a static 1 px stone Edge mount side right rail inside each edge mount, 186, 176, 158 at 0.7, ZIndex 1. Fix commit `ed88abc51`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Binder mount top inner rail

- **Fault / gap:** The binder card mount had a bold lip but no quiet inner rail under it, so the top edge looked thick and flat.
- **Fix:** Add a static 1 px stone Mount rail top line inside each binder mount at x 10, y 3, 186, 176, 158 at 0.75, ZIndex 1. Fix commit `7edf19fe2`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Back inset left side line

- **Fault / gap:** The companion card back inset had top and foot marks but no side rails, so the inset edge read open at billboard size.
- **Fix:** Add a static stone Back inset side left rail inside the back inset at scale 0.05, 0.5, 0.012 by 0.78, 110, 103, 92 at 0.8, ZIndex 0. Fix commit `f84a55a03`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Back inset right side line

- **Fault / gap:** The companion card back inset had a left rail but no right rail, so the inset read unbalanced at billboard size.
- **Fix:** Add a static stone Back inset side right rail inside the back inset at scale 0.95, 0.5, 0.012 by 0.78, 110, 103, 92 at 0.8, ZIndex 0. Fix commit `7e809bb90`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal play id guard

- **Fault / gap:** playReveal accepted a table or non-finite girlId and could open a stale reveal path from a bad caller.
- **Fix:** Return early from playReveal unless girlId is a string or a finite number before the girl lookup. Fix commit `1b74b8955`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Collection byId non-finite cleanup

- **Fault / gap:** drawPageNow kept a non-finite numeric girl id in byId because its old guard stopped at NaN only.
- **Fix:** Remove non-finite numeric keys from byId after the collection lookup is built. Fix commit `aadb9b987`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal chip fallback print cleanup

- **Fault / gap:** The announce chip fallback set the chip text from a raw id whose control characters were only cleaned later.
- **Fix:** Clean control characters from the chip fallback text immediately before the next fallback branch. Fix commit `517718339`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Party edge valid id guard

- **Fault / gap:** drawEdge accepted a party member whose id was a table or non-finite number after the lookup returned a row.
- **Fix:** Insert an edge card only when its resolved girl id is a string or finite number. Fix commit `c7b4c596c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal line plate inner edge

- **Fault / gap:** The reveal line plate had a dark core but no quiet stone top edge, so the tap hint plate read flat on black.
- **Fix:** Add a static 1 px stone Reveal line edge at the top inside the reveal line plate, 186, 176, 158 at 0.6, ZIndex 41. Fix commit `df03e5b89`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Back spine top cap

- **Fault / gap:** The companion back spine line had no cap at its top end, so it ended bluntly at billboard distance.
- **Fix:** Add a static stone Back spine top cap inside the spine line at scale 0.5, 0.04, 186, 176, 158 at 0.55, ZIndex 1. Fix commit `88d1f8289`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Page divider base line

- **Fault / gap:** The tap page divider had a rim line but no dark base line, so the title block and ability area read fused.
- **Fix:** Add a static dark Page divider base line at scale 0.06, 0.184, 0.88 by 0.004, FRAME_INK at 0.55, ZIndex 2. Fix commit `9f6b41003`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Back medallion foot line plus pass 20 guard

- **Fault / gap:** The companion back medallion had a top highlight but no dark foot line, and pass 20 had no single guard for parity, polish rules and all 20 tests.
- **Fix:** Add a static dark Back medallion foot line inside the medallion at scale 0.5, 0.82, 23, 19, 16 at 0.35, ZIndex 1; add the pass 20 guard test. Fix commit `e0496b7b3`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass20/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass20_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Pass 20 close-out (TEST ONLY)

- **Status:** closed on the repo side. 20 fresh rounds, each with a new test that failed first on the old source then a real static fix in the card lane, applied to BETA and byte-identical map copies. All rounds TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Scope:** only `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and their map copies changed in game source. `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` untouched; movement stays closed; R6 only, no R15; art parked. Static polish rules kept: no tween or animated finish, no gold, purple or rainbow frame or halo, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans only, neutral stone/ink colours, companion card hidden by default with B.
- **Rounds:** 16 static finish rounds (R1-R12, R17-R19, R20) and 4 odd-data guard fixes (R13 playReveal id guard, R14 byId non-finite cleanup, R15 reveal chip fallback cleanup, R16 party edge valid id guard) plus the pass 20 guard test in R20. Fix commits: Name plate top inner line R1 `3c4bb2249`; Name plate base inner line R2 `d91ce2803`; Art inset left rail R3 `bd243a597`; Art inset right rail R4 `d3cd9c815`; Ability pill base line R5 `ba31cdf19`; Detail mount top lip R6 `3c2d0371c`; Detail mount bottom foot R7 `c57a6448a`; Party edge mount left rail R8 `e78b642f5`; Party edge mount right rail R9 `ed88abc51`; Binder mount top inner rail R10 `7edf19fe2`; Back inset left side line R11 `f84a55a03`; Back inset right side line R12 `7e809bb90`; Reveal play id guard R13 `1b74b8955`; Collection byId non-finite cleanup R14 `aadb9b987`; Reveal chip fallback print cleanup R15 `517718339`; Party edge valid id guard R16 `c7b4c596c`; Reveal line plate inner edge R17 `df03e5b89`; Back spine top cap R18 `88d1f8289`; Page divider base line R19 `9f6b41003`; Back medallion foot line plus pass 20 guard R20 `e0496b7b3`.
- **New helper and tests:** `scripts/test/card_pass20_pin.py`, `scripts/test/test_card_pass20_round01.py` to `test_card_pass20_round20.py` (21 tests; round 20 has the guard as a second method). Every round test failed first, then passed after its fix.
- **Proof:** `captures/card-audit-pass20/round-01..20/` has 20 before/after SVG pairs and 20 `proof.md` (60 tracked files, force-added because `captures/` is gitignored). These are synthetic mockups, NOT Studio Play frames.
- **Ledger and board:** 20 `card look pass 20` rows in `docs/PROOF-LEDGER.md`, all hashed to the fix commits above, 0 pending (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3658 rows` after the rows). Per-round Central-time `FROM: BUCK` headings plus this close-out heading on `BOARD-BUFFY.md`.
- **Checks on the final tree:** focused pass 20 `python3 -m unittest discover -s scripts/test -p 'test_card_pass20_round*.py'` `Ran 21 tests`, `OK`; focused pass 19 `Ran 21 tests`, `OK`; focused card suite `python3 -m unittest discover -s scripts/test -p 'test_card*.py'` `Ran 528 tests`, `OK (skipped=34)`; `python3 -m unittest scripts.test.test_count_mirror` `Ran 2 tests`, `OK` at 7123 on the final merged tree after pickaxe pass 53 (7083 at pass 20 close); `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` `QUEUE OK`; `test_map_audit_loop` `Ran 9 tests`, `OK`; `cmp` shows all three BETA/map source pairs byte-identical. Full suite: `Ran 7083 tests in 139.487s`, `FAILED (failures=3, skipped=1840)` = 3 outside-lane world baseline failures (`test_world_pass4_round20` x2: `test_both_copies_lower_crest_light`, `test_crest_and_glow_contract_stay`; `test_world_pass5_round3` x1: `test_mouth_lamp`), not touched. On the merged tree after guardian sweep 14 and NPC pass 21 (7103 tests): `Ran 7103 tests in 139.200s`, `FAILED (failures=6, skipped=1852)` = those 3 world baseline failures plus 3 outside-lane stale pins from merged main (`test_map_pass19_round19` People.luau walkSpeed line, `test_map_pass2_round3` DeepWell pulse ring guard, `test_world_pass12_round10` short text UTF-8), not touched; proof ledger 3678 TEST ONLY rows after NPC pass 21. After pickaxe pass 53 and guardian sweep 15 merge (7123 tests): `Ran 7123 tests in 139.444s`, `FAILED (failures=6, skipped=1852)` = the same 6 outside-lane failures above, not touched; proof ledger 3698 TEST ONLY rows after pickaxe pass 53.
- **Outcome:** pass 20 closed on the repo side; pass 21 is next free. Studio Play checklist below is still owed on TahaLaptop.

## Studio Play checklist owed on TahaLaptop (pass 19 checklist kept, plus pass 20 additions)

Pass 19 checklist items 1-21 stay as written in `docs/CARD-AUDIT-PASS19.md`. Pass 20 adds:

22. Card face at 320 px: the stone Name plate top line (R1), dark Name plate base line (R2) and Art inset left/right rails (R3, R4) sit inside the name plate and picture window with no text or art clipped.
23. Tap page at 320 px: the dark Ability pill base line (R5) and Page divider base line (R19) read quiet under the top highlights; pill text, heading and sentence are not covered.
24. Party edge cards at 320 px: the left and right edge mount rails (R8, R9) complete the top lip and foot with no gap or overlap over the title or HUD.
25. Binder grid at 320 px: the Mount rail top line (R10) reads inside each card mount without doubling the lip or clipping the card.
26. Detail panel at 320 px: the Detail mount lip (R6) and foot (R7) frame the detail card without covering the card face or the scroll area.
27. Reveal cinema at 320 px: the Reveal line edge (R17) reads on the black backdrop; the tap hint stays crisp and skip still works; no flashy motion.
28. Companion card back (B to show, hidden by default): the back inset side left/right rails (R11, R12), back spine top cap (R18) and medallion foot line (R20) read at billboard distance with no motion.
29. Odd data / Output: a bad id passed to `playReveal` does nothing (R13); non-finite numeric keys are removed from the collection lookup (R14); reveal chip fallback text is cleaned immediately (R15); `drawEdge` skips invalid party ids (R16); no Output errors on meet, tap, swap, reveal, rotate and narrow resize.
