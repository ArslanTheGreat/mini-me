# Card look pass 19 - card finish rails, edge mounts, detail and reveal depth and odd-data guards (TEST ONLY)

Pass 19 follows pass 18 (`docs/CARD-AUDIT-PASS18.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass19/`, adds one `card look pass 19` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 19 brief: finish the static frame depth on the card face and tap page, the party edge mounts, the detail panel and reveal mount, and the companion back medallion, then close odd-data gaps around detail refresh, bad art rows, Escape cleanup, grid and edge tap ids, input sanitizing and stat text formatting. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Text box top inner line

- **Fault / gap:** The card text box had edge and side marks but no quiet inner top line, so the ability row sat under a flat dark edge.
- **Fix:** Add a static 1 px stone Text box top line at x 10, y 107 inside the card text box, 186, 176, 158 at 0.6, ZIndex 4. Fix commit `86c2b8e3f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Text box base inner line

- **Fault / gap:** The card text box had no quiet inner base line, so the stat row touched the lower edge with no depth.
- **Fix:** Add a static 1 px dark Text box base line at x 10, y 131 inside the card text box, 23, 19, 16 at 0.5, ZIndex 4. Fix commit `7b744f23a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Token plate base line

- **Fault / gap:** The round shape token plate had a top highlight but no lower inner line, so the 14 px plate read as a soft disc.
- **Fix:** Add a static 1 px dark Plate base line at x 3, y 11 inside the token plate, 23, 19, 16 at 0.55, ZIndex 5. Fix commit `1f78e4555`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Ability pill top highlight

- **Fault / gap:** The tap page ability pill had a dark core and edge but no quiet top highlight inside the pill.
- **Fix:** Add a static stone Page pill top highlight inside the ability pill at scale 0.05, 0.1 size 0.9 by 0.12, 0.55 light, ZIndex 4. Fix commit `c5beb80d0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Bond track base line

- **Fault / gap:** The tap page bond track had a top lip and fill highlight but no dark inner base line under the fill.
- **Fix:** Add a static 1 px dark Bond track base line inside the bond track at scale 0.02, 0.78 size 0.96 by 0.1, 0.55 dark, ZIndex 4. Fix commit `08baec59d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Party edge mount lip

- **Fault / gap:** The party edge card mounts had thin 1 px top marks, so the edge card read weaker than the bold binder mounts at 320 px.
- **Fix:** Add a static 2 px stone Edge mount lip at the top inside each edge mount, 186, 176, 158 at 0.45, ZIndex 1. Fix commit `2db8233ea`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Party edge mount foot

- **Fault / gap:** The party edge mounts had a thin 1 px base line only, so the bottom edge stayed muddy on the dark HUD.
- **Fix:** Add a static 2 px dark Edge mount foot at the bottom inside each edge mount, 23, 19, 16 at 0.15, ZIndex 1. Fix commit `bd99aab65`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Detail panel left side rail

- **Fault / gap:** The card detail panel had top and foot bands but no side rails along the scroll body, so the panel edge read open at 320 px.
- **Fix:** Add a static 1 px stone Detail side left rail inside the detail panel at x 2 below the header, 186, 176, 158 at 0.7, ZIndex 38. Fix commit `01916ca4b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Detail panel right side rail

- **Fault / gap:** The detail panel had a left rail but no right rail, so the right edge of the scroll body stayed open and unbalanced.
- **Fix:** Add a static 1 px stone Detail side right rail at the right edge below the header, 186, 176, 158 at 0.7, ZIndex 38. Fix commit `050c27df9`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Reveal mount foot band

- **Fault / gap:** The reveal mount had a bold top band but only a 1 px dark base line, so the lower mount edge looked weak on the black cinema backdrop.
- **Fix:** Add a static 2 px stone Reveal foot band at the bottom inside the reveal mount, 186, 176, 158 at 0.45, ZIndex 40. Fix commit `68d798882`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Reveal name plate edge

- **Fault / gap:** The reveal name plate had a dark ink core but no stone edge cue, so the left side of the name block floated on the black cinema backdrop.
- **Fix:** Add a static 2 px stone Reveal name edge on the left side of the reveal name plate, 186, 176, 158 at 0.45, ZIndex 41. Fix commit `7f43a9b77`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Back medallion top highlight

- **Fault / gap:** The companion back medallion had a dark core, ring and bar, but no quiet top highlight to give the plate depth at billboard size.
- **Fix:** Add a static stone Back medallion top highlight inside the medallion at scale 0.5, 0.18 size 0.3 by 0.04, 0.55 light, ZIndex 1. Fix commit `d6d399236`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Detail refresh valid id guard

- **Fault / gap:** refreshAllNow reopened the detail panel for any non-nil detailGirlId, including a table or non-finite number.
- **Fix:** Reopen detail on refresh only when detailGirlId is a string or a finite number. Fix commit `d46b585eb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail bad row cleanup

- **Fault / gap:** openDetail returned early on a non-table art row without clearing detailGirlId, the detail title or the open panel.
- **Fix:** Clear detailGirlId, reset the title to CARD and hide the detail panel when the resolved row is not a table. Fix commit `ea1623967`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Escape clears detail id

- **Fault / gap:** The Escape key closed the detail panel but left detailGirlId set, so a later refresh could reopen the detail.
- **Fix:** Clear detailGirlId on any Escape press before the detail-first close branch runs. Fix commit `2cfa3bca0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Grid tap valid id guard

- **Fault / gap:** A grid card tap callback could send a table or non-finite girl id to SetParty and openDetail.
- **Fix:** Return early from the grid card tap callback when girl.id is not a string or finite number. Fix commit `e4a163d79`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Edge tap valid id guard

- **Fault / gap:** An edge card tap callback could clone the party list and call SetParty with a table or non-finite girl id.
- **Fix:** Return early from the edge card tap callback when girl.id is not a string or finite number. Fix commit `347705f10`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Announce chip print id cleanup

- **Fault / gap:** announceCard printed the raw girl id, so control characters from a string id could enter the Output log.
- **Fix:** Clean control characters from the girl id in the announceCard ready print with a printId string. Fix commit `86b93b6a5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Stat text finite guard

- **Fault / gap:** statText could format a NaN, infinite or out-of-range level or bond percentage from a bad caller.
- **Fix:** Clamp level to 0..999 and bondPercent to 0..100 as finite integers before statText formats the line. Fix commit `b4f66eb3e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Page base edge line plus pass 19 guard

- **Fault / gap:** The tap page base bar ended without a dark edge line, and pass 19 had no single guard for parity, polish rules, markers and all 20 tests.
- **Fix:** Add a static 1 px dark Page base edge at scale 0.06, 0.990 size 0.88 by 0.003, 0.55 dark, ZIndex 2; add the pass 19 guard test. Fix commit `405efe270`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass19/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass19_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Pass 19 close-out (TEST ONLY)

- **Status:** closed on the repo side. 20 fresh rounds, each with a new test that failed first on the old source then a real static fix in the card lane, applied to BETA and byte-identical map copies. All rounds TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Scope:** only `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and their map copies changed in game source. `SAVE-LOCK.md` read only; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` untouched; movement stays closed; R6 only, no R15; art parked. Static polish rules kept: no tween or animated finish, no gold, purple or rainbow frame or halo, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans only, neutral stone/ink colours, companion card hidden by default with B.
- **Rounds:** 13 static finish rounds (Text box top R1 `86c2b8e3f`, Text box base R2 `7b744f23a`, Plate base R3 `1f78e4555`, Page pill top R4 `c5beb80d0`, Bond track base R5 `08baec59d`, Edge mount lip R6 `2db8233ea`, Edge mount foot R7 `bd99aab65`, Detail side left R8 `01916ca4b`, Detail side right R9 `050c27df9`, Reveal foot band R10 `68d798882`, Reveal name edge R11 `7f43a9b77`, Back medallion top R12 `d6d399236`, Page base edge R13 `d46b585eb`) and 7 odd-data guards (detail refresh id R14 `ea1623967`, openDetail bad row cleanup R15 `2cfa3bca0`, Escape detail id clear R16 `e4a163d79`, grid tap id guard R17 `347705f10`, edge tap id guard R18 `86b93b6a5`, announce print cleanup R19 `b4f66eb3e`, statText finite clamp R20 `405efe270` plus the pass 19 guard test in R20).
- **New helper and tests:** `scripts/test/card_pass19_pin.py`, `scripts/test/test_card_pass19_round01.py` to `test_card_pass19_round20.py` (21 tests; round 20 has the guard as a second method). Every round test failed first, then passed after its fix.
- **Proof:** `captures/card-audit-pass19/round-01..20/` has 20 before/after SVG pairs and 20 `proof.md` (60 tracked files, force-added because `captures/` is gitignored). These are synthetic mockups, NOT Studio Play frames.
- **Ledger and board:** 20 `card look pass 19` rows in `docs/PROOF-LEDGER.md`, all hashed to the fix commits above, 0 pending (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3638 rows` after the pickaxe progression merge (3636 at pass 19 close)). Per-round Central-time `FROM: BUCK` headings plus this close-out heading on `BOARD-BUFFY.md`. During the close-out an old merge duplicate of the two 2026-12-16 map audit round 6 board blocks had unfixed bullet labels; both duplicate blocks were converted to plain `**Roasted:**`, `**Fixed:**`, `**Verified:**`, `**New problems:**` labels with every sentence kept so `test_map_audit_loop` passes (9 tests OK).
- **Checks on the final tree:** focused pass 19 `python3 -m unittest discover -s scripts/test -p 'test_card_pass19_round*.py'` `Ran 21 tests`, `OK`; focused card suite `python3 -m unittest discover -s scripts/test -p 'test_card*.py'` `Ran 507 tests`, `OK (skipped=34)`; `python3 -m unittest scripts.test.test_count_mirror` `Ran 2 tests`, `OK` at 7051; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` `QUEUE OK`; `cmp` shows all three BETA/map source pairs byte-identical. Full suite first run before the board label repair: `Ran 7051 tests in 144.751s`, `FAILED (failures=4, skipped=1837)` = 1 own-merge duplicate board format (repaired) + 3 outside-lane baseline failures (`test_world_pass4_round20` x2, `test_world_pass5_round3` x1, not touched). Final full-suite rerun on the merged tree (with pickaxe progression): `Ran 7062 tests in 140.297s`, `FAILED (failures=4, skipped=1840)` = 1 count mirror mismatch (fixed by syncing the mirror to 7062; focused `Ran 2 tests OK`) + 3 outside-lane world baseline failures (`test_world_pass4_round20` x2, `test_world_pass5_round3` x1, not touched). Before that merge the repair rerun was `Ran 7051 tests in 139.421s`, `FAILED (failures=3, skipped=1837)` with the same 3 world failures.
- **Outcome:** pass 19 closed on the repo side; pass 20 is next free. Studio Play checklist below is still owed on TahaLaptop.

## Studio Play checklist owed on TahaLaptop (pass 18 checklist kept, plus pass 19 additions)

Pass 18 checklist items 1-14 stay as written in `docs/CARD-AUDIT-PASS18.md`. Pass 19 adds:

15. Card face at 320 px: the 1 px stone Text box top line (R1) and dark Text box base line (R2) sit inside the card text box with no overlap over ability or stat text; the token plate base line (R3) keeps the price text crisp.
16. Tap page at 320 px: Page pill top line (R4), Bond track base line (R5) and Page base edge (R13) stay inside their frames; heading, facts and bond text are not clipped.
17. Party edge cards at 320 px: each edge mount shows its 2 px stone lip (R6) and dark foot (R7); cards do not cover the binder title or HUD.
18. Detail panel at 320 px: the left and right stone side rails (R8, R9) run below the header and above the footer without covering text or the scroll area.
19. Reveal cinema at 320 px: the dark foot band (R10) and dark name edge (R11) read on the black backdrop; name and tap hint remain crisp; skip still works.
20. Companion card back (B to show, hidden by default): the dark medallion top highlight (R12) reads at billboard distance without hiding the ring or center bar; no flashy motion.
21. Odd data / Output: refresh detail with a bad id does not reopen a stale page (R14); a bad art row resets the title and closes the detail (R15); Escape clears the detail id (R16); grid and edge taps with a bad id do nothing (R17, R18); announce text prints with no control characters (R19); bad level or bond values clamp in `statText` (R20); no Output errors through meet, tap, swap, reveal, rotate and narrow resize.
