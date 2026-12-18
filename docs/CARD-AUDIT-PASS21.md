# Card look pass 21 - card face, tap page, edge, mount and reveal inner finish and odd-data guards (TEST ONLY)

Pass 21 follows pass 20 (`docs/CARD-AUDIT-PASS20.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass21/`, adds one `card look pass 21` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 21 brief: finish the inner depth on the card name plate, art inset, text box and rarity strip, the tap page sides, divider caps, description foot and bond track, the edge mount foot, detail mount rail and reveal name plate edge, then close odd-data gaps around page heading fallback text, non-string page facts fields, collection lookup stray keys and edge slot names. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Name plate left inner line

- **Fault / gap:** The name plate had top and base lines but no left inner edge, so the name block read open on the left at 320 px.
- **Fix:** Add a static 1 px stone Name plate left line at x 10, y 12, 1 by 21, FRAME_RIM at 0.65, ZIndex 4. Fix commit `be6d42f9d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7124; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Name plate right inner line

- **Fault / gap:** The name plate had a left inner line but no right inner line, so the name block read unbalanced at 320 px.
- **Fix:** Add a static 1 px stone Name plate right line at x 85, y 12, 1 by 21, FRAME_RIM at 0.65, ZIndex 4. Fix commit `1a65e09e4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7125; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Art inset top rail

- **Fault / gap:** The art inset had side rails but no quiet top rail, so the picture frame read open at the top.
- **Fix:** Add a static 1 px stone Art inset top rail inside the art window at x 3, y 3, 78 by 1, FRAME_RIM at 0.65, ZIndex 4. Fix commit `ed707d43b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7126; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Art inset bottom rail

- **Fault / gap:** The art inset had a top rail but no bottom rail, so the picture window read open along the base.
- **Fix:** Add a static 1 px stone Art inset bottom rail inside the art window at x 3, y 46, 78 by 1, FRAME_RIM at 0.65, ZIndex 4. Fix commit `9318aa0cb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7127; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Text box right inner line

- **Fault / gap:** The framed text box had an inner left side line but no right side line, so the footer box read open on the right.
- **Fix:** Add a static 1 px stone Text box right line at x 87, y 108, 1 by 24, FRAME_RIM at 0.55, ZIndex 4. Fix commit `5328b02b5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7128; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Rarity divider line

- **Fault / gap:** The rarity strip had a rank tick but no quiet dark divider before the rank badge, so the word and badge read fused at 320 px.
- **Fix:** Add a static 1 px dark Rarity divider line at x 68, y 94, 1 by 8, FRAME_INK at 0.55, ZIndex 4. Fix commit `41f09f976`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7129; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page side left inner line

- **Fault / gap:** The tap page had a top lip but no quiet left inner rail, so the page edge read open beside the rank band.
- **Fix:** Add a static stone Page side left line at scale 0.02, 0.06, 0.004 by 0.88, FRAME_RIM at 0.65, ZIndex 2. Fix commit `1afcc0569`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7130; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page side right inner line

- **Fault / gap:** The tap page had a left inner rail but no right inner rail, so the page frame read unbalanced at 320 px.
- **Fix:** Add a static stone Page side right line at scale 0.976, 0.06, 0.004 by 0.88, FRAME_RIM at 0.65, ZIndex 2. Fix commit `6814cf522`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7131; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Page divider left cap

- **Fault / gap:** The tap page divider had a top and base line but no left end cap, so the line ended bluntly beside the rank band.
- **Fix:** Add a static stone Page divider left cap at scale 0.06, 0.178, 0.004 by 0.010, FRAME_RIM at 0.5, ZIndex 3. Fix commit `65aecb343`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7132; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Page divider right cap

- **Fault / gap:** The tap page divider had a left cap but no right cap, so the divider read open on the right.
- **Fix:** Add a static stone Page divider right cap at scale 0.936, 0.178, 0.004 by 0.010, FRAME_RIM at 0.5, ZIndex 3. Fix commit `a99101157`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7133; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Description foot inner line

- **Fault / gap:** The ability sentence box had a stone foot line but no dark inner line above it, so the box base looked thick at 320 px.
- **Fix:** Add a static dark Description foot inner line inside the box at scale 0.04, 0.92, 0.92 by 0.02, FRAME_INK at 0.55, ZIndex 3. Fix commit `f2390cb7f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7134; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Bond track left cap

- **Fault / gap:** The bond track had top and base rails but no left inner cap, so the meter end read open.
- **Fix:** Add a static stone Bond track left cap at scale 0.02, 0.18, 0.02 by 0.64, FRAME_RIM at 0.6, ZIndex 4. Fix commit `b7a7b8de5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7135; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Bond track right cap

- **Fault / gap:** The bond track had a left cap but no right cap, so the meter read open at the right end.
- **Fix:** Add a static stone Bond track right cap at scale 0.96, 0.18, 0.02 by 0.64, FRAME_RIM at 0.6, ZIndex 4. Fix commit `521462b35`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7136; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Party edge mount foot inner line

- **Fault / gap:** The party edge mount had a bold foot but no quiet inner line above it, so the foot looked thick against the HUD.
- **Fix:** Add a static 1 px stone Edge mount foot line inside each edge mount at 4 px insets, 186, 176, 158 at 0.75, ZIndex 1. Fix commit `fdc84d9ba`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7137; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Detail mount top inner rail

- **Fault / gap:** The detail mount had a bold lip but no quiet inner rail under it, so the top edge looked heavier than the card mounts.
- **Fix:** Add a static 1 px stone Detail mount rail top line inside the detail mount at x 10, y 3, 186, 176, 158 at 0.75, ZIndex 38. Fix commit `5df54cc68`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7138; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal name plate right edge

- **Fault / gap:** The reveal name plate had a stone left edge but no right edge, so the name block read open on the right on black.
- **Fix:** Add a static stone Reveal name edge right at the right inset, 186, 176, 158 at 0.45, ZIndex 41. Fix commit `611f7c5c5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7139; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Page heading fallback control cleanup

- **Fault / gap:** The page heading fell back to the raw girl id after a blank name, so control characters in an id could reach the label.
- **Fix:** Clean control characters from the heading text after the id fallback and before the empty check. Fix commit `a882a6d64`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7140; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Page facts non-string fields guard

- **Fault / gap:** The page facts line formatted raw family, role and rarity fields even when a bad row passed a table or number, so a non-string field could error or render raw.
- **Fix:** Copy the row with string-safe family, role and Rough rarity defaults before the facts line when any of those three fields is not a string. Fix commit `aee601311`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7141; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Collection byId stray key cleanup

- **Fault / gap:** The collection lookup kept table, boolean or function id keys in byId, so a malformed roster row could leave a stray key in the lookup.
- **Fix:** Add a second cleanup pass over byId that removes any key that is not a string or a number. Fix commit `13b0bceae`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7142; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Edge slot control cleanup plus pass 21 guard

- **Fault / gap:** An edge party slot name copied control characters from a string id, so a bad id could leave an invisible or broken slot name.
- **Fix:** Clean control characters from the final edge slot name after the blank and whitespace fallbacks. Fix commit `06c497ec5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass21/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass21_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7144; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Pass 21 close-out (TEST ONLY)

- **Status:** closed on the repo side. 20 fresh rounds, each with a new test that failed first on the old source then a real static or odd-data fix in the card lane, applied to BETA and byte-identical map copies. All rounds TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Scope:** only `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and their map copies changed in game source. `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` untouched; movement stays closed; R6 only, no R15; art parked. Static polish rules kept: no tween or animated finish, no gold, purple or rainbow frame or halo, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans only, neutral stone/ink colours, companion card hidden by default with B.
- **Rounds:** 16 static finish rounds (R1-R16: name plate left/right, art inset top/bottom, text box right, rarity divider, page side left/right, page divider left/right caps, description foot inner, bond track left/right caps, edge mount foot line, detail mount rail top, reveal name right edge) and 4 odd-data guard fixes (R17 page heading fallback control cleanup, R18 page facts non-string fields guard, R19 collection byId stray key cleanup, R20 edge slot control cleanup) plus the pass 21 guard test in R20. Fix commits: Name plate left inner line R1 `be6d42f9d`; Name plate right inner line R2 `1a65e09e4`; Art inset top rail R3 `ed707d43b`; Art inset bottom rail R4 `9318aa0cb`; Text box right inner line R5 `5328b02b5`; Rarity divider line R6 `41f09f976`; Page side left inner line R7 `1afcc0569`; Page side right inner line R8 `6814cf522`; Page divider left cap R9 `65aecb343`; Page divider right cap R10 `a99101157`; Description foot inner line R11 `f2390cb7f`; Bond track left cap R12 `b7a7b8de5`; Bond track right cap R13 `521462b35`; Party edge mount foot inner line R14 `fdc84d9ba`; Detail mount top inner rail R15 `5df54cc68`; Reveal name plate right edge R16 `611f7c5c5`; Page heading fallback control cleanup R17 `a882a6d64`; Page facts non-string fields guard R18 `aee601311`; Collection byId stray key cleanup R19 `13b0bceae`; Edge slot control cleanup plus pass 21 guard R20 `06c497ec5`.
- **New helper and tests:** `scripts/test/card_pass21_pin.py`, `scripts/test/test_card_pass21_round01.py` to `test_card_pass21_round20.py` (21 tests; round 20 has the guard as a second method). Every round test failed first, then passed after its fix.
- **Proof:** `captures/card-audit-pass21/round-01..20/` has 20 before/after SVG pairs and 20 `proof.md` (60 tracked files, force-added because `captures/` is gitignored). These are synthetic mockups, NOT Studio Play frames.
- **Ledger and board:** 20 `card look pass 21` rows in `docs/PROOF-LEDGER.md`, all hashed to the fix commits above, 0 pending (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3718 rows`). Per-round Central-time `FROM: BUCK` headings plus this close-out heading on `BOARD-BUFFY.md`.
- **Checks on the final tree:** focused pass 21 `python3 -m unittest discover -s scripts/test -p 'test_card_pass21_round*.py'` `Ran 21 tests`, `OK`; focused pass 20 `Ran 21 tests`, `OK`; focused card suite `python3 -m unittest discover -s scripts/test -p 'test_card*.py'` `Ran 549 tests`, `OK (skipped=34)`; `python3 -m unittest scripts.test.test_count_mirror` `Ran 2 tests`, `OK` at 7144; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` `QUEUE OK`; `test_map_audit_loop` `Ran 9 tests`, `OK`; `cmp` shows all three BETA/map source pairs byte-identical. Full suite: `Ran 7144 tests in 140.116s`, `FAILED (failures=6, skipped=1852)` = 6 outside-lane failures (`test_world_pass4_round20` x2, `test_world_pass5_round3` x1, `test_map_pass19_round19` x1, `test_map_pass2_round3` x1, `test_world_pass12_round10` x1), not touched. On the merged tree after guardian sweeps 19/20 and the local Studio lighting lane (7152 tests): `Ran 7152 tests in 140.615s`, `FAILED (failures=8, skipped=1852)` = the same 6 outside-lane failures plus 2 outside-lane stale world lighting preset pins (`test_world_pass4_round8` x2), not touched. On the final merged tree after NPC pass 22, pickaxe feel pass 55 and guardian sweep 21 (7196 tests): focused pass 21 `Ran 21 tests`, `OK`; focused card suite `Ran 549 tests`, `OK (skipped=34)`; count mirror `Ran 2 tests`, `OK` at 7196; `test_map_audit_loop` `Ran 9 tests`, `OK` after merge cleanup removed old duplicate map audit round 6 board blocks; proof ledger clean (3762 TEST ONLY rows); full suite `Ran 7196 tests in 137.729s`, `FAILED (failures=8, skipped=1866)` = the same 8 outside-lane failures, not touched.
- **Outcome:** pass 21 closed on the repo side; pass 22 is next free. Studio Play checklist below is still owed on TahaLaptop.

## Studio Play checklist owed on TahaLaptop (pass 20 checklist kept, plus pass 21 additions)

Pass 20 checklist items 1-29 stay as written in `docs/CARD-AUDIT-PASS20.md` and pass 19 items 1-21 in `docs/CARD-AUDIT-PASS19.md`. Pass 21 adds:

30. Card face at 320 px: Name plate left/right inner lines (R1, R2), Art inset top/bottom rails (R3, R4), Text box right line (R5) and Rarity divider (R6) read quiet inside the frame with no text or art clipped.
31. Tap page at 320 px: Page side left/right lines (R7, R8), Page divider left/right caps (R9, R10), Description foot inner line (R11) and Bond track left/right caps (R12, R13) sit inside the page with no overlap on heading, sentence or bond line.
32. Party edge cards at 320 px: Edge mount foot inner line (R14) sits above the foot with no thick edge or overlap over the card or HUD.
33. Detail panel at 320 px: Detail mount rail top (R15) reads under the lip with no doubled lip or clipped card face.
34. Reveal cinema at 320 px: Reveal name plate right edge (R16) balances the left edge; the name stays readable on black and no flashy motion is added.
35. Odd data / Output: page heading fallback control characters are cleaned (R17); non-string family, role or rarity defaults before the facts line (R18); stray non-string/non-number collection lookup keys are removed (R19); edge slot names clean control characters (R20); no Output errors on meet, tap, swap, reveal, rotate and narrow resize.
