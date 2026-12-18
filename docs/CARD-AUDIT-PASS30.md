# Card look pass 30 - mount rail, mount foot, page caps, description caps, reveal corners and print fallback guard (TEST ONLY)

Pass 30 follows origin card look pass 29 (`docs/CARD-AUDIT-PASS29.md`, fix commit `d1970476f`, close commit `9645600cd`) and pass 28 (`docs/CARD-AUDIT-PASS28.md`). Origin moved while this side worked: another chat closed card look pass 29 mid-run. Origin pass 29 and its files, proof, ledger rows and headings were kept untouched. This side merged origin keeping both sides and renumbered its duplicate work to the next free number, pass 30. The overlapping duplicate finish rounds (detail foot band cap left, detail title plate corners, reveal chip top corners) were dropped in favor of origin pass 29 and replaced with 7 fresh page finish rounds (Page title band caps, Page top lip caps, Description top caps and Description foot caps), so pass 30 has 20 fresh rounds and keeps both side fixes together in byte-identical BETA and map copies.

Every round has a focused test that failed first. For the 13 kept rounds the original run failed 21 of 21 before fixes (`captures/card-audit-pass30/failing-first.log`); for the 7 replacement rounds all 7 failed first before the merge fixes (`captures/card-audit-pass30/replacement-failing-first.log`). Each round records proof under `captures/card-audit-pass30/round-01..20/`, one `card look pass 30` TEST ONLY ledger row, and per-round and close-out Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone. Master order kept: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth or seam colour file or test was edited, inspected or walked. Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion shows by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Rounds 01-20

## Round 01 - Edge mount rail top

- **Fault / gap:** The Edge mount had a top lip and corners but no inner top rail, so the mount top read open above its card.
- **Fix:** Add a static Edge mount rail top inside edgeMount at offset 10, 3, size 1 x -20 by 1, stone at 0.75, ZIndex 1. Fix commit `7ac5e1f14`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round01.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Mount foot line

- **Fault / gap:** The card mount had a foot band but no foot line inside it, so the bottom edge read flat and open.
- **Fix:** Add a static Mount foot line inside mount at offset 4 from the left, 4 from the bottom, size 1 x -8 by 1, stone at 0.75, ZIndex 1. Fix commit `9f2f4f3af`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round02.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Page title band cap left

- **Fault / gap:** The Page title band ran to its left edge with no end cap, so the left end read open under the title.
- **Fix:** Add a static Page title band cap left on page at scale 0.056, 0.148, size 0.006 x 0.022, FRAME_RIM at 0.55, ZIndex 3. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round03.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Detail foot band cap right

- **Fault / gap:** The Detail foot band had a left cap but no right end cap, so the right end read open.
- **Fix:** Add a static Detail foot band cap right at right DETAIL_PAD + 3, 7 from the bottom, 3 x 2, stone at 0.45, ZIndex 39. Fix commit `7df0d8efe`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round04.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Page title band cap right

- **Fault / gap:** The Page title band ran to its right edge with no end cap, so the right end read open under the title.
- **Fix:** Add a static Page title band cap right on page at scale 0.938, 0.148, size 0.006 x 0.022, FRAME_RIM at 0.55, ZIndex 3. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round05.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Page top lip cap left

- **Fault / gap:** The Page top lip had corners below it but no left end cap, so the left end read open.
- **Fix:** Add a static Page top lip cap left on page at scale 0.056, 0.024, size 0.006 x 0.008, FRAME_RIM at 0.55, ZIndex 2. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round06.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page top lip cap right

- **Fault / gap:** The Page top lip had corners below it but no right end cap, so the right end read open.
- **Fix:** Add a static Page top lip cap right on page at scale 0.938, 0.024, size 0.006 x 0.008, FRAME_RIM at 0.55, ZIndex 2. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round07.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Description top cap left

- **Fault / gap:** The Description top rail had top corners but no left end cap, so the left end read open.
- **Fix:** Add a static Description top cap left inside sentenceBox at scale 0.032, 0.034, size 0.012 x 0.032, FRAME_RIM at 0.55, ZIndex 2. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round08.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Reveal name plate corner top left

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the top left corner read open.
- **Fix:** Add a static Reveal name plate corner top left inside cinemaNamePlate at offset 2, 2, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `b7c690dfb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round09.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Reveal name plate corner top right

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the top right corner read open.
- **Fix:** Add a static Reveal name plate corner top right inside cinemaNamePlate at right 3, top 2, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `75fccbd27`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round10.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Reveal name plate corner bottom left

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the bottom left corner read open.
- **Fix:** Add a static Reveal name plate corner bottom left inside cinemaNamePlate at left 2, bottom 3, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `4f2c0a8e4`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round11.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Reveal name plate corner bottom right

- **Fault / gap:** The Reveal name plate rails met without a corner token, so the bottom right corner read open.
- **Fix:** Add a static Reveal name plate corner bottom right inside cinemaNamePlate at right 3, bottom 3, 1 x 1, stone at 0.75, ZIndex 40. Fix commit `c26368e39`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round12.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Description top cap right

- **Fault / gap:** The Description top rail had top corners but no right end cap, so the right end read open.
- **Fix:** Add a static Description top cap right inside sentenceBox at scale 0.956, 0.034, size 0.012 x 0.032, FRAME_RIM at 0.7, ZIndex 2. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round13.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Description foot caps left and right

- **Fault / gap:** The Description foot rail ended flat with no end caps, so both foot corners read open.
- **Fix:** Add static Description foot cap left and Description foot cap right inside sentenceBox at scale 0.032, 0.932 and 0.956, 0.932, size 0.012 x 0.056, FRAME_RIM at 0.55 and 0.7, ZIndex 2. Fix commit `f06938e78`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round14.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Reveal chip corner bottom left

- **Fault / gap:** The Reveal chip bottom rail stopped short of the left side rail at the bottom left corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner bottom left inside revealChip at left 6, bottom 10, 2 x 7, stone at 0.7, ZIndex 40. Fix commit `947aec92f`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round15.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal chip corner bottom right

- **Fault / gap:** The Reveal chip bottom rail stopped short of the right side rail at the bottom right corner, leaving an open notch.
- **Fix:** Add a static Reveal chip corner bottom right inside revealChip at right 8, bottom 10, 2 x 7, stone at 0.7, ZIndex 40. Fix commit `32da0ee23`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round16.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Page base caps left and right

- **Fault / gap:** The Page base bar and edges ended flat with no end caps, so both page foot corners read open.
- **Fix:** Add static Page base cap left and Page base cap right on page at scale 0.057, 0.975 and 0.937, 0.975, size 0.006 x 0.018, FRAME_RIM at 0.5, ZIndex 3. Fix commit `ace10868d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round17.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Page stat lip caps left and right

- **Fault / gap:** The Page stat lip ran across the strip with no end caps, so both ends read open.
- **Fix:** Add static Page stat lip cap left and Page stat lip cap right on statStrip at scale 0.03, 0.72 and 0.955, 0.72, size 0.015 x 0.12, stone at 0.55, ZIndex 3. Fix commit `45f01c86e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round18.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Page title lip caps left and right

- **Fault / gap:** The Page title lip ended before the title side rails with no end caps, so both ends read open.
- **Fix:** Add static Page title lip cap left and Page title lip cap right on page at scale 0.060, 0.144 and 0.930, 0.144, size 0.010 x 0.020, stone at 0.5, ZIndex 2. Fix commit `5bfa10c1e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round19.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Print blank fallback guard

- **Fault / gap:** When a card id was whitespace-only or control-only, the announce log printed a blank id between [Cards] and ready.
- **Fix:** Guard printId after control cleanup: when the cleaned id has no visible character, set it to ?, so the Output line stays readable; the chip fallback is unchanged. Fix commit `b4a5de6dd`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass30/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass30_round20.py` failed first, then passed; BETA and map copies identical (`cmp` clean).
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **Outcome:** pass 30 is closed on the repo side as the renumbered next free pass after origin closed pass 29 mid-run; origin pass 29 is untouched. 20 fresh rounds (19 static finish rounds and 1 odd-data guard) plus the pass 30 guard test in round 20 make 21 new tests. Fix commits are `7ac5e1f14`, `9f2f4f3af`, `7df0d8efe`, `b7c690dfb`, `75fccbd27`, `4f2c0a8e4`, `c26368e39`, `947aec92f`, `32da0ee23`, `ace10868d`, `45f01c86e`, `5bfa10c1e`, `b4a5de6dd` and merge/fix commit `f06938e78` for the 7 replacement page rounds; helper `scripts/test/card_pass30_pin.py`; 20 round tests under `scripts/test/test_card_pass30_round01..20.py`; 60 proof files under `captures/card-audit-pass30/round-01..20/` (40 SVG mockups and 20 `proof.md`) plus failure logs; 20 hashed `card look pass 30` TEST ONLY ledger rows; per-round and close-out Central-time `FROM: BUCK` headings on `BOARD-BUFFY.md`. Origin pass 29 files and proof under `captures/card-audit-pass29/` stay untouched. The pass 19 printId pin now includes the guard in the merged print block so the old cleanup check stays green.
- **Checks:** focused pass 30 `Ran 21 tests OK`; focused pass 29 `Ran 21 tests OK`; focused pass 28 `Ran 21 tests OK`; focused card suite `Ran 739 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 7638; all three card BETA/map source pairs byte-identical; `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4175 rows`); `queue_check.py` `QUEUE OK`; board heading test OK; `maintain.py --check --tests 7638` consistent. Full suite not required for this pass; cloud tests only.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` unedited; R6 only, no R15; movement stays closed; mine work off limits and untouched; art left alone.

## Studio Play checklist owed on TahaLaptop (pass 29 and earlier kept, plus pass 30 additions)

Origin pass 29 checklist items 71-73 stay as written in `docs/CARD-AUDIT-PASS29.md`, pass 28 items 66-70 stay as written in `docs/CARD-AUDIT-PASS28.md`, pass 27 items 61-65 stay as written in `docs/CARD-AUDIT-PASS27.md`, pass 26 items 56-60 stay as written in `docs/CARD-AUDIT-PASS26.md`, pass 25 items 51-55 stay as written in `docs/CARD-AUDIT-PASS25.md`, pass 24 items 46-50 stay as written in `docs/CARD-AUDIT-PASS24.md`, pass 23 items 41-45 stay as written in `docs/CARD-AUDIT-PASS23.md`, pass 22 items 36-40 stay as written in `docs/CARD-AUDIT-PASS22.md`, and pass 21 items 30-35 stay as written in `docs/CARD-AUDIT-PASS21.md`. Pass 30 adds:

74. Card mounts at 320 px: Edge mount rail top (R1) and Mount foot line (R2) sit quiet inside their mounts with no clipped card art and no thick edge; Detail foot band cap right (R4) closes the band beside origin pass 29 cap left.
75. Tap page title and top at 320 px: Page title band caps left and right (R3, R5) and Page top lip caps left and right (R6, R7) sit quiet with no title overlap and no thick edge.
76. Tap page description at 320 px: Description top caps left and right (R8, R13) and Description foot caps left and right (R14) sit quiet with no sentence overlap and no thick edge.
77. Reveal and tap page at 320 px: Reveal name plate corners (R9-R12), Reveal chip bottom corners (R15, R16), Page base caps, Page stat lip caps and Page title lip caps (R17-R19) close quietly with no clipped name or page text and no thick edge.
78. Bad-data safety at 320 px: a whitespace-only or control-only card id in the announce line prints a visible `?` between `[Cards]` and `ready` (R20), with no blank id and no Output error; the chip fallback stays unchanged.
