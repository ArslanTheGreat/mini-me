# Card look pass 28 - plate corners, bond track corners, title corners, header caps and ability blank guard (TEST ONLY)

Pass 28 follows pass 27 (`docs/CARD-AUDIT-PASS27.md`) and the floating-card default fix on main. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and under `captures/card-audit-pass28/`, adds one `card look pass 28` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 28 brief: close the remaining quiet finish gaps on the card face plates (bond line plate top and base rails; facts, heritage and bond line plate corners), the bond track bottom corners, the tap page title top corners and the binder tier header rule caps; then close an odd-data gap where a control-only or whitespace-only ability left the ability pill and sentence blank.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Bond line plate top rail

- **Fault / gap:** The bond line plate had rails left and right but no top rail, so the top edge read open around the level and bond line text.
- **Fix:** Add a static Bond line plate top rail inside bondLinePlate at scale 0.02, 0.06, size 0.96 x 0.04, TITLE_HIGHLIGHT_INK at 0.55, ZIndex 5. Fix commit `387d14e8e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round01.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Bond line plate base rail

- **Fault / gap:** The bond line plate had rails left and right and a new top rail but no base rail, so the lower edge read open.
- **Fix:** Add a static Bond line plate base rail inside bondLinePlate at scale 0.02, 0.90, size 0.96 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `abe49fe1d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round02.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Facts plate corner top left

- **Fault / gap:** The facts plate side rail started below the top rail, so the top left corner read open.
- **Fix:** Add a static Facts plate corner top left inside factsPlate at scale 0.02, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `4e4427321`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round03.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Facts plate corner top right

- **Fault / gap:** The facts plate side rail started below the top rail, so the top right corner read open.
- **Fix:** Add a static Facts plate corner top right inside factsPlate at scale 0.96, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `50a67825a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round04.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Facts plate corner bottom left

- **Fault / gap:** The facts plate side rail ended above the base rail, so the bottom left corner read open.
- **Fix:** Add a static Facts plate corner bottom left inside factsPlate at scale 0.02, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `3dca7d414`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round05.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Facts plate corner bottom right

- **Fault / gap:** The facts plate side rail ended above the base rail, so the bottom right corner read open.
- **Fix:** Add a static Facts plate corner bottom right inside factsPlate at scale 0.96, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `ac0bff91e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round06.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Heritage plate corner top left

- **Fault / gap:** The heritage plate side rail started below the top rail, so the top left corner read open.
- **Fix:** Add a static Heritage plate corner top left inside heritagePlate at scale 0.02, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `a2479c6f2`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round07.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Heritage plate corner top right

- **Fault / gap:** The heritage plate side rail started below the top rail, so the top right corner read open.
- **Fix:** Add a static Heritage plate corner top right inside heritagePlate at scale 0.96, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `5f209b861`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round08.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Heritage plate corner bottom left

- **Fault / gap:** The heritage plate side rail ended above the base rail, so the bottom left corner read open.
- **Fix:** Add a static Heritage plate corner bottom left inside heritagePlate at scale 0.02, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `629927e09`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round09.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Heritage plate corner bottom right

- **Fault / gap:** The heritage plate side rail ended above the base rail, so the bottom right corner read open.
- **Fix:** Add a static Heritage plate corner bottom right inside heritagePlate at scale 0.96, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `f0f7aa320`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round10.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Bond line plate corner top left

- **Fault / gap:** The bond line plate side rail started below the top rail, so the top left corner read open.
- **Fix:** Add a static Bond line plate corner top left inside bondLinePlate at scale 0.02, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `813c25295`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round11.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Bond line plate corner top right

- **Fault / gap:** The bond line plate side rail started below the top rail, so the top right corner read open.
- **Fix:** Add a static Bond line plate corner top right inside bondLinePlate at scale 0.96, 0.10, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `b7e3c1bf4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round12.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Bond line plate corner bottom left

- **Fault / gap:** The bond line plate side rail ended above the base rail, so the bottom left corner read open.
- **Fix:** Add a static Bond line plate corner bottom left inside bondLinePlate at scale 0.02, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `5d7b1fdbb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round13.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Bond line plate corner bottom right

- **Fault / gap:** The bond line plate side rail ended above the base rail, so the bottom right corner read open.
- **Fix:** Add a static Bond line plate corner bottom right inside bondLinePlate at scale 0.96, 0.86, size 0.02 x 0.04, FRAME_RIM at 0.6, ZIndex 5. Fix commit `bb1c2d94f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round14.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Bond track corner bottom left

- **Fault / gap:** The bond track had top corners and side rails but no bottom left corner before the base rail.
- **Fix:** Add a static Bond track corner bottom left inside bondTrack at scale 0.02, 0.80, size 0.02 x 0.02, FRAME_RIM at 0.6, ZIndex 4. Fix commit `4cc6dd92e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round15.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Bond track corner bottom right

- **Fault / gap:** The bond track had top corners and side rails but no bottom right corner before the base rail.
- **Fix:** Add a static Bond track corner bottom right inside bondTrack at scale 0.96, 0.80, size 0.02 x 0.02, FRAME_RIM at 0.6, ZIndex 4. Fix commit `2fefa550d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round16.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Page title top corner left

- **Fault / gap:** The page title left side started below the title top lip, leaving the top left corner open.
- **Fix:** Add a static Page title top corner left inside page at scale 0.06, 0.04, size 0.006 x 0.01, FRAME_RIM at 0.6, ZIndex 2. Fix commit `958df88fa`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round17.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Page title top corner right

- **Fault / gap:** The page title right side started below the title top lip, leaving the top right corner open.
- **Fix:** Add a static Page title top corner right inside page at scale 0.934, 0.04, size 0.006 x 0.01, FRAME_RIM at 0.6, ZIndex 2. Fix commit `d040c853f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round18.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Header line caps left and right

- **Fault / gap:** The binder tier header rule ran edge to edge with no end caps, so both ends read open under the header.
- **Fix:** Add static Header line cap left and Header line cap right inside headRule at the left and right ends, 3 x 3 stone at 0.55, ZIndex 31. Fix commit `153d00c6f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round19.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Ability blank fallback guard

- **Fault / gap:** When an ability string was control-only or whitespace-only, control cleanup left no visible text, so the ability pill and sentence read blank.
- **Fix:** Guard abilityParts after control cleanup: when the raw ability is non-empty and the cleaned text has no visible character, set it to ? so the pill and sentence stay visible; a missing ability stays blank. Fix commit `5c2161984`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass28/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass28_round20.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 28 is closed on the repo side. 20 fresh rounds (19 static finish rounds and 1 odd-data guard) plus the pass 28 guard test in round 20 make 21 new tests. Fix commits run from R1 `387d14e8e` to R20 `5c2161984`; helper `scripts/test/card_pass28_pin.py`; 20 round tests under `scripts/test/test_card_pass28_round01..20.py`; 60 proof files under `captures/card-audit-pass28/round-01..20/` (40 SVG mockups and 20 `proof.md`); 20 hashed `card look pass 28` TEST ONLY ledger rows; per-round and close-out Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`.
- **Checks:** focused pass 28 `Ran 21 tests OK`; focused card suite `Ran 697 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7529; all three card BETA/map source pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4068 rows`); `queue_check.py` `QUEUE OK`; `test_pickaxe_pass335` round 19 board heading `Ran 1 test OK`; `maintain.py --check --tests 7529` consistent. Full suite not required for this pass; cloud tests only.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (pass 27 and earlier kept, plus pass 28 additions)

Pass 27 checklist items 61-65 stay as written in `docs/CARD-AUDIT-PASS27.md`, pass 26 items 56-60 stay as written in `docs/CARD-AUDIT-PASS26.md`, pass 25 items 51-55 stay as written in `docs/CARD-AUDIT-PASS25.md`, pass 24 items 46-50 stay as written in `docs/CARD-AUDIT-PASS24.md`, pass 23 items 41-45 stay as written in `docs/CARD-AUDIT-PASS23.md`, pass 22 items 36-40 stay as written in `docs/CARD-AUDIT-PASS22.md`, and pass 21 items 30-35 stay as written in `docs/CARD-AUDIT-PASS21.md`. Pass 28 adds:

66. Card face at 320 px: Bond line plate top and base rails (R1, R2), Facts plate corners (R3-R6), Heritage plate corners (R7-R10) and Bond line plate corners (R11-R14) sit quiet inside their plates with no clipped text and no thick edge.
67. Card face at 320 px: Bond track bottom corners left and right (R15, R16) close quietly before the base rail with no edge gap and no thick edge.
68. Tap page at 320 px: Page title top corners left and right (R17, R18) close quietly under the title lip with no title overlap and no thick edge.
69. Binder page at 320 px: Header line caps left and right (R19) finish the tier header rule quietly with no clipped header text and no thick edge.
70. Bad-data safety at 320 px: a control-only or whitespace-only ability shows a visible `?` on the ability pill and sentence (R20), with no blank ability and no Output error; a missing ability stays blank.

