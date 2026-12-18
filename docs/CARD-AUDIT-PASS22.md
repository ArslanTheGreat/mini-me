# Card look pass 22 - card face, tap page, edge, mount and reveal cap finish plus odd-data guards (TEST ONLY)

Pass 22 follows pass 21 (`docs/CARD-AUDIT-PASS21.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass22/`, adds one `card look pass 22` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 22 brief: finish quiet inner caps and feet on the text box rail, token plate, rank badge, page band edge, page facts rule, heritage rule, bond track rail, party edge mount, detail mount and reveal name edges, then close odd-data gaps around collection card slot names, non-string page level data and non-string card name fallback. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Text box rail foot

- **Fault / gap:** The text box rail ended at y 130 with no foot, so the rail floated above the base line at 320 px.
- **Fix:** Add a static 2 x 1 stone Text box rail foot at x 7, y 130, Color3.fromRGB(186, 176, 158) at 0.5, ZIndex 4. Fix commit `70d629610`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7197; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Token plate left inner line

- **Fault / gap:** The token medallion plate had top and base lines but no left inner line, so the plate read open on the left.
- **Fix:** Add a static 1 x 6 stone Token plate left line inside tokenPlate at x 2, y 4, FRAME_RIM at 0.6, ZIndex 5. Fix commit `42fe2274a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7198; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Token plate right inner line

- **Fault / gap:** The token medallion plate had a left inner line but no right inner line, so the plate read unbalanced.
- **Fix:** Add a static 1 x 6 stone Token plate right line inside tokenPlate at x 11, y 4, FRAME_RIM at 0.6, ZIndex 5. Fix commit `e96277a69`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7199; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Rank badge side left cap

- **Fault / gap:** The rank badge had top and foot lines but no left side cap, so the badge edge read open on the left at 320 px.
- **Fix:** Add a static 1 x 8 stone Rank badge side left cap inside rankBadge at x 1, y 3, FRAME_RIM at 0.6, ZIndex 6. Fix commit `9405a957a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7200; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Rank badge side right cap

- **Fault / gap:** The rank badge had a left side cap but no right side cap, so the badge edge read unbalanced.
- **Fix:** Add a static 1 x 8 stone Rank badge side right cap inside rankBadge at x 12, y 3, FRAME_RIM at 0.6, ZIndex 6. Fix commit `3a58c91a0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7201; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page band edge foot cap

- **Fault / gap:** The tap page band edge ended at scale y 0.96 with no foot cap, so the band edge read open at the base.
- **Fix:** Add a static stone Page band edge foot at scale 0.044, 0.955, 0.004 by 0.005, light stone at 0.45, ZIndex 3. Fix commit `6b3d38e51`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7202; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page facts rule left cap

- **Fault / gap:** The tap page facts rule had no left end cap, so the rule read open beside the description box at 320 px.
- **Fix:** Add a static stone Page facts left cap at scale 0.06, 0.744, 0.006 by 0.020, FRAME_RIM at 0.5, ZIndex 3. Fix commit `37eb2e86d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7203; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page facts rule right cap

- **Fault / gap:** The tap page facts rule had a left end cap but no right end cap, so the rule read open on the right.
- **Fix:** Add a static stone Page facts right cap at scale 0.934, 0.744, 0.006 by 0.020, FRAME_RIM at 0.5, ZIndex 3. Fix commit `1daf3cbf3`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7204; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Heritage rule left cap

- **Fault / gap:** The tap page heritage rule had no left end cap, so the rule read open at the start of the label.
- **Fix:** Add a static stone Heritage rule left cap at scale 0.09, 0.931, 0.006 by 0.014, FRAME_RIM at 0.5, ZIndex 3. Fix commit `a2900f893`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7205; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Heritage rule right cap

- **Fault / gap:** The tap page heritage rule had a left end cap but no right end cap, so the rule read open on the right.
- **Fix:** Add a static stone Heritage rule right cap at scale 0.904, 0.931, 0.006 by 0.014, FRAME_RIM at 0.5, ZIndex 3. Fix commit `c2b01210c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7206; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Bond track top rail

- **Fault / gap:** The bond track had a lip and end caps but no quiet top rail, so the meter top edge read open.
- **Fix:** Add a static stone Bond track top rail inside bondTrack at scale 0.02, 0.04, 0.96 by 0.12, FRAME_RIM at 0.65, ZIndex 4. Fix commit `afc032506`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7207; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Edge mount side foot left

- **Fault / gap:** The party edge mount left side ended at the foot with no small cap, so the side line read open at the base.
- **Fix:** Add a static 1 x 1 stone Edge mount side foot left cap inside each edge mount at x 1, y -3 from the base, transparency 0.7, ZIndex 1. Fix commit `1510eb17f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7208; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Edge mount side foot right

- **Fault / gap:** The party edge mount right side ended at the foot with no small cap, so the side line read open at the base.
- **Fix:** Add a static 1 x 1 stone Edge mount side foot right cap inside each edge mount at x -2 from the right, y -3 from the base, transparency 0.7, ZIndex 1. Fix commit `d60795de3`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7209; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Detail mount foot inner line

- **Fault / gap:** The detail mount had a bold foot but no quiet inner line above it, so the foot looked thick against the panel.
- **Fix:** Add a static 1 px stone Detail mount foot line inside the detail mount at 4 px insets, transparency 0.75, ZIndex 38. Fix commit `3252e2339`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7210; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal mount top inner rail

- **Fault / gap:** The reveal mount had a bold top band but no quiet inner rail under it, so the top edge looked heavier than the detail mount.
- **Fix:** Add a static 1 px stone Reveal mount rail top inside the reveal mount at x 10, y 3, 20 px width inset, transparency 0.75, ZIndex 40. Fix commit `0db7233c2`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7211; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal name edge top cap

- **Fault / gap:** The reveal name plate had left and right edges but no top cap, so the name frame read open at the top.
- **Fix:** Add a static 1 px stone Reveal name edge top between the left and right name edges at y -116 from the base, transparency 0.55, ZIndex 41. Fix commit `d5c6cfb18`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7212; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal name edge bottom cap

- **Fault / gap:** The reveal name plate had a top cap but no bottom cap, so the name frame read open at the bottom above the hint line.
- **Fix:** Add a static 1 px stone Reveal name edge bottom between the left and right name edges at y -39 from the base, transparency 0.55, ZIndex 41. Fix commit `b3ce4dd7a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7213; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Collection card slot control cleanup

- **Fault / gap:** A collection grid slot name copied control characters from a string id, so a bad id could leave an invisible or broken slot name.
- **Fix:** Clean control characters from the final collection card slot name after the blank and whitespace fallbacks, before LayoutOrder is set. Fix commit `2fd00aea1`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7214; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Page level non-string guard

- **Fault / gap:** The tap page passed a raw level field to tonumber, so a bad row with a table or boolean level could error instead of showing level 1.
- **Fix:** Copy the page row with level set to 0 before the level and bond conversion when g.level is not a string or number. Fix commit `96b548074`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7215; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Card name non-string fallback guard

- **Fault / gap:** A card row with a non-string name kept an empty name label even when its id was valid, so the card face could show no name at all.
- **Fix:** Fall back to the cleaned id when the name is not a string and the label is still blank, then to ? when no usable id exists. Fix commit `3d0a09913`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass22/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass22_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7217; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

