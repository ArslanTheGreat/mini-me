# Card look pass 29 - mount rail, mount foot, detail and reveal plate corners, chip corners, page caps and print fallback guard (TEST ONLY)

Pass 29 follows pass 28 (`docs/CARD-AUDIT-PASS28.md`) on current main. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and under `captures/card-audit-pass29/`, adds one `card look pass 29` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 29 brief: close the remaining quiet finish gaps on the binder card mount, edge mount and detail and reveal plates (edge mount rail top, mount foot line, detail foot band caps, detail title plate corners, reveal name plate corners, reveal chip corners and page base, stat lip and title lip caps); then close an odd-data gap where a whitespace-only card id left the announce Output line blank.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Edge mount rail top

- **Fault / gap:** The Edge mount had a top lip and corners but no inner top rail, so the mount top read open above its card.
- **Fix:** Add a static Edge mount rail top inside edgeMount at offset 10, 3, size 1 x -20 by 1, stone at 0.75, ZIndex 1. Fix commit `7ac5e1f14`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round01.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Mount foot line

- **Fault / gap:** The card mount had a foot band but no foot line inside it, so the bottom edge read flat and open.
- **Fix:** Add a static Mount foot line inside mount at offset 4 from the left, 4 from the bottom, size 1 x -8 by 1, stone at 0.75, ZIndex 1. Fix commit `9f2f4f3af`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round02.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Detail foot band cap left

- **Fault / gap:** The Detail foot band ran to its left edge with no end cap, so the left end read open.
- **Fix:** Add a static Detail foot band cap left at left DETAIL_PAD, 7 from the bottom, 3 x 2, stone at 0.45, ZIndex 39. Fix commit `537a28b02`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round03.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Detail foot band cap right

- **Fault / gap:** The Detail foot band ran to its right edge with no end cap, so the right end read open.
- **Fix:** Add a static Detail foot band cap right at right DETAIL_PAD + 3, 7 from the bottom, 3 x 2, stone at 0.45, ZIndex 39. Fix commit `7df0d8efe`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round04.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Detail title plate corner top left

- **Fault / gap:** The Detail title plate rails met without a corner token, so the top left corner read open.
- **Fix:** Add a static Detail title plate corner top left inside detailTitlePlate at offset 6, 2, 1 x 1, stone at 0.7, ZIndex 39. Fix commit `4e701fe04`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round05.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Detail title plate corner top right

- **Fault / gap:** The Detail title plate rails met without a corner token, so the top right corner read open.
- **Fix:** Add a static Detail title plate corner top right inside detailTitlePlate at right 7, top 2, 1 x 1, stone at 0.7, ZIndex 39. Fix commit `1e46a4081`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round06.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Detail title plate corner bottom left

- **Fault / gap:** The Detail title plate rails met without a corner token, so the bottom left corner read open.
- **Fix:** Add a static Detail title plate corner bottom left inside detailTitlePlate at left 6, bottom 3, 1 x 1, stone at 0.7, ZIndex 39. Fix commit `319130a63`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round07.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Detail title plate corner bottom right

- **Fault / gap:** The Detail title plate rails met without a corner token, so the bottom right corner read open.
- **Fix:** Add a static Detail title plate corner bottom right inside detailTitlePlate at right 7, bottom 3, 1 x 1, stone at 0.7, ZIndex 39. Fix commit `52986f247`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round08.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Reveal name plate corner top left

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the top left corner read open.
- **Fix:** Add a static Reveal name plate corner top left inside cinemaNamePlate at offset 2, 2, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `b7c690dfb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round09.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Reveal name plate corner top right

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the top right corner read open.
- **Fix:** Add a static Reveal name plate corner top right inside cinemaNamePlate at right 3, top 2, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `75fccbd27`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round10.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Reveal name plate corner bottom left

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the bottom left corner read open.
- **Fix:** Add a static Reveal name plate corner bottom left inside cinemaNamePlate at left 2, bottom 3, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `4f2c0a8e4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round11.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal name plate corner bottom right

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the bottom right corner read open.
- **Fix:** Add a static Reveal name plate corner bottom right inside cinemaNamePlate at right 3, bottom 3, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `c26368e39`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round12.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Reveal chip corner top left

- **Fault / gap:** The Reveal chip top rail stopped short of the left side rail at the top left corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner top left inside revealChip at offset 6, 2, 2 x 8, stone at 0.7, ZIndex 40. Fix commit `40799371c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round13.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Reveal chip corner top right

- **Fault / gap:** The Reveal chip top rail stopped short of the right side rail at the top right corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner top right inside revealChip at right 8, top 2, 2 x 8, stone at 0.7, ZIndex 40. Fix commit `9bcfa6f3b`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round14.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal chip corner bottom left

- **Fault / gap:** The Reveal chip bottom rail stopped short of the left side rail at the bottom left corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner bottom left inside revealChip at left 6, bottom 10, 2 x 7, stone at 0.7, ZIndex 40. Fix commit `947aec92f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round15.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal chip corner bottom right

- **Fault / gap:** The Reveal chip bottom rail stopped short of the right side rail at the bottom right corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner bottom right inside revealChip at right 8, bottom 10, 2 x 7, stone at 0.7, ZIndex 40. Fix commit `32da0ee23`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round16.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Page base caps left and right

- **Fault / gap:** The Page base bar and edges ended flat with no end caps, so both page foot corners read open.
- **Fix:** Add static Page base cap left and Page base cap right on page at scale 0.057, 0.975 and 0.937, 0.975, size 0.006 x 0.018, FRAME_RIM at 0.5, ZIndex 3. Fix commit `ace10868d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round17.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Page stat lip caps left and right

- **Fault / gap:** The Page stat lip ran across the strip with no end caps, so both ends read open.
- **Fix:** Add static Page stat lip cap left and Page stat lip cap right on statStrip at scale 0.03, 0.72 and 0.955, 0.72, size 0.015 x 0.12, stone at 0.55, ZIndex 3. Fix commit `45f01c86e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round18.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Page title lip caps left and right

- **Fault / gap:** The Page title lip ended before the title side rails with no end caps, so both ends read open.
- **Fix:** Add static Page title lip cap left and Page title lip cap right on page at scale 0.060, 0.144 and 0.930, 0.144, size 0.010 x 0.020, stone at 0.5, ZIndex 2. Fix commit `5bfa10c1e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round19.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Print blank fallback guard

- **Fault / gap:** When a card id was whitespace-only or control-only, the announce log printed a blank id between [Cards] and ready.
- **Fix:** Guard printId after control cleanup: when the cleaned id has no visible character, set it to ?, so the Output line stays readable; the chip fallback is unchanged. Fix commit `b4a5de6dd`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass29/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass29_round20.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 29 is closed on the repo side. 20 fresh rounds (19 static finish rounds and 1 odd-data guard) plus the pass 29 guard test in round 20 make 21 new tests. The pass 19 printId pin in `scripts/test/test_card_pass19_round18.py` now includes the new guard between the printId cleanup and the announce print, so the old cleanup check stays green. Fix commits run from R1 `7ac5e1f14` to R20 `b4a5de6dd`; helper `scripts/test/card_pass29_pin.py`; 20 round tests under `scripts/test/test_card_pass29_round01..20.py`; 60 proof files under `captures/card-audit-pass29/round-01..20/` (40 SVG mockups and 20 `proof.md`); 20 hashed `card look pass 29` TEST ONLY ledger rows; per-round and close-out Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`. Origin moved to `3972a373f` before pass 29 work and was merged first.
- **Checks:** focused pass 29 `Ran 21 tests OK`; focused card suite `Ran 718 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7555; all three card BETA/map source pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4093 rows`); `queue_check.py` `QUEUE OK`; `test_pickaxe_pass335` board heading `Ran 1 test OK`; `maintain.py --check --tests 7555` consistent. Full suite not required for this pass; cloud tests only.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (pass 28 and earlier kept, plus pass 29 additions)

Pass 28 checklist items 66-70 stay as written in `docs/CARD-AUDIT-PASS28.md`, pass 27 items 61-65 stay as written in `docs/CARD-AUDIT-PASS27.md`, pass 26 items 56-60 stay as written in `docs/CARD-AUDIT-PASS26.md`, pass 25 items 51-55 stay as written in `docs/CARD-AUDIT-PASS25.md`, pass 24 items 46-50 stay as written in `docs/CARD-AUDIT-PASS24.md`, pass 23 items 41-45 stay as written in `docs/CARD-AUDIT-PASS23.md`, pass 22 items 36-40 stay as written in `docs/CARD-AUDIT-PASS22.md`, and pass 21 items 30-35 stay as written in `docs/CARD-AUDIT-PASS21.md`. Pass 29 adds:

71. Card mounts at 320 px: Edge mount rail top (R1) and Mount foot line (R2) sit quiet inside their mounts with no clipped card art and no thick edge.
72. Detail panel at 320 px: Detail foot band caps left and right (R3, R4) and Detail title plate corners (R5-R8) sit quiet with no clipped title text and no thick edge.
73. Reveal page at 320 px: Reveal name plate corners (R9-R12) and Reveal chip corners (R13-R16) close quietly with no clipped name or chip text and no thick edge.
74. Tap page at 320 px: Page base caps, Page stat lip caps and Page title lip caps (R17-R19) sit quiet with no title, stat or page text overlap and no thick edge.
75. Bad-data safety at 320 px: a whitespace-only or control-only card id in the announce line prints a visible `?` between `[Cards]` and `ready` (R20), with no blank id and no Output error; the chip fallback stays unchanged.
