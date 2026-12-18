# Card look pass 23 - card face, tap page, edge, mount and reveal finish plus odd-data guards (TEST ONLY)

Pass 23 follows pass 22 (`docs/CARD-AUDIT-PASS22.md`) on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test and count mirror, records proof here and under `captures/card-audit-pass23/`, adds one `card look pass 23` ledger row with the fix commit hash, posts a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, commits and pushes to `main`.

Pass 23 brief: finish quiet frame rail feet, text box right rail and foot, token plate foot rail, band top cap, page band edge cap, page rank sides, description box corners, party edge corners, collection mount side feet, reveal mount foot line and reveal line edge bottom; then close odd-data gaps around non-string page heritage data plus infinite reveal viewport values and a non-finite chip placement width. SVG files are synthetic mockups drawn from the source numbers, NOT Studio Play frames.

Rules kept: R6 only, no R15, movement stays closed, protected `Pickaxe.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish, feminine card art left alone (art is parked until Master sends new cards). Static polish rules kept: no tween, no animated finish, no gold, purple or rainbow frame or halo, no distinct frame shape, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours and ink, subtle rank cues only, no placeholder or clipped text; companion card stays hidden by default with B; cards stay readable and bold at 320 px. All rounds TEST ONLY, 0 Studio Play frames.

## Round 01 - Frame rail foot left

- **Fault / gap:** The left frame rail ended at y 125 with no foot, so the outer rail stopped short above the corner bracket.
- **Fix:** Add a static 2 x 1 stone Frame rail foot left at x 3, y 125, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 2. Fix commit `069816298`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-01/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7250; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Frame rail foot right

- **Fault / gap:** The right frame rail ended at y 125 with no foot, so the outer rail stopped short above the corner bracket.
- **Fix:** Add a static 2 x 1 stone Frame rail foot right at x 91, y 125, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 2. Fix commit `4e508743d`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-02/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7251; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Text box right rail

- **Fault / gap:** The text box had a left inner rail at x 7 but no right inner rail, so the right side of the box read bare.
- **Fix:** Add a static 2 x 20 stone Text box right rail at x 88, y 110, Color3.fromRGB(186, 176, 158) at 0.5, ZIndex 4. Fix commit `dca758632`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-03/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7252; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 04 - Text box right rail foot

- **Fault / gap:** The new text box right rail ended at y 130 with no foot, so it mirrored the left rail shaft but not its base stop.
- **Fix:** Add a static 2 x 1 stone Text box right rail foot at x 88, y 130, Color3.fromRGB(186, 176, 158) at 0.5, ZIndex 4. Fix commit `6451e077c`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-04/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7253; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 05 - Token plate foot rail

- **Fault / gap:** The token medallion plate had a base line at y 11 but no inner foot rail above it, so the bottom edge read flat.
- **Fix:** Add a static 8 x 1 stone Token plate foot rail inside tokenPlate at x 3, y 10, FRAME_RIM at 0.6, ZIndex 5. Fix commit `52009c085`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-05/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7254; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Band top cap

- **Fault / gap:** The rarity edge band had a foot cap at the base but no top cap, so its top end stopped bare under the title edge.
- **Fix:** Add a static 3 x 1 rank-colour Band top cap at x 6, y 6, rank colour at 0.4, ZIndex 4. Fix commit `2a0a2d3a1`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-06/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7255; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 07 - Page band edge cap

- **Fault / gap:** The page band edge had a foot cap at y 0.955 but no top cap at y 0.04, so the slim edge line read open at the top.
- **Fix:** Add a static 0.004 x 0.005 stone Page band edge cap at x 0.044, y 0.04, Color3.fromRGB(186, 176, 158) at 0.45, ZIndex 3. Fix commit `3784e05d5`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-07/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7256; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 08 - Page rank side left

- **Fault / gap:** The page rank badge had top and foot rails but no left side line, so the badge frame read open on the left.
- **Fix:** Add a static 0.04 x 0.6 stone Page rank side left inside pageRank at x 0.04, y 0.2, FRAME_RIM at 0.6, ZIndex 6. Fix commit `35056ca82`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-08/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7257; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 09 - Page rank side right

- **Fault / gap:** The page rank badge had a left side line but no right side line, so the badge frame read unbalanced.
- **Fix:** Add a static 0.04 x 0.6 stone Page rank side right inside pageRank at x 0.92, y 0.2, FRAME_RIM at 0.6, ZIndex 6. Fix commit `53cf4df61`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-09/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7258; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Description top corner left

- **Fault / gap:** The description box top line and left side line stopped short of each other, leaving an open top-left corner.
- **Fix:** Add a static 0.015 x 0.06 stone Description top corner left inside sentenceBox at x 0.04, y 0.06, FRAME_RIM at 0.55, ZIndex 2. Fix commit `aa7a24741`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-10/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7259; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Description top corner right

- **Fault / gap:** The description box top line and right side line stopped short of each other, leaving an open top-right corner.
- **Fix:** Add a static 0.015 x 0.06 stone Description top corner right inside sentenceBox at x 0.945, y 0.06, FRAME_RIM at 0.7, ZIndex 2. Fix commit `d1bb4acd0`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-11/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7260; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Edge mount corner top left

- **Fault / gap:** The party edge mount top line met the left side with a one-pixel notch at the corner, so the mount read open at top left.
- **Fix:** Add a static 1 x 1 stone Edge mount corner top left at x 1, y 1, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 1. Fix commit `64c258059`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-12/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7261; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 13 - Edge mount corner top right

- **Fault / gap:** The party edge mount had a left top corner cap but no right top corner cap, so the top edge read open at right.
- **Fix:** Add a static 1 x 1 stone Edge mount corner top right at x 1, y 1 from the right edge, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 1. Fix commit `fb6cc4f71`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-13/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7262; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 14 - Mount side foot left

- **Fault / gap:** The collection card mount left side line stopped above the foot band with no side foot cap, so the sleeve corner looked open.
- **Fix:** Add a static 1 x 1 stone Mount side foot left inside mount at x 1, y 1 from the bottom, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 1. Fix commit `d10925e5a`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-14/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7263; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Mount side foot right

- **Fault / gap:** The collection card mount right side line stopped above the foot band with no side foot cap, so the sleeve corner looked open.
- **Fix:** Add a static 1 x 1 stone Mount side foot right inside mount at x 1, y 1 from the bottom right, Color3.fromRGB(186, 176, 158) at 0.7, ZIndex 1. Fix commit `e01227335`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-15/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7264; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Reveal mount foot line

- **Fault / gap:** The reveal mount had a bold foot band but no quiet inner foot line above it, so the bottom edge read thick against the card.
- **Fix:** Add a static 1 px stone Reveal mount foot line inside cinemaMount at 4 px insets, Color3.fromRGB(186, 176, 158) at 0.75, ZIndex 40. Fix commit `27e0bc5d6`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-16/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7265; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Reveal line edge bottom

- **Fault / gap:** The reveal hint plate had a top edge line but no bottom edge line, so the hint strip read open at the bottom.
- **Fix:** Add a static 1 px stone Reveal line edge bottom inside cinemaLinePlate at x 6, y 25, Color3.fromRGB(186, 176, 158) at 0.65, ZIndex 41. Fix commit `0420b30dc`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-17/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7266; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 18 - Page heritage non-string guard

- **Fault / gap:** The page reached the heritage branch with a non-string heritage value and returned early instead of dropping only that field, so bad heritage data took the whole page down the early path.
- **Fix:** Copy the page row with heritage cleared when heritage is present and not a string, before the existing heritage branch runs. Fix commit `3b14004bb`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-18/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7267; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Reveal viewport infinity guard

- **Fault / gap:** The reveal heartbeat accepted an infinite viewport width or height, so the size guard only caught NaN and low values while infinity flowed into the width math.
- **Fix:** Clamp infinite viewport width and height to the 320 and 480 fallbacks inside the reveal heartbeat before the max width math. Fix commit `b5c3facd3`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-19/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7268; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

## Round 20 - Chip placement finite width guard

- **Fault / gap:** The reveal chip placement used the raw gui width, so a NaN or infinite width skipped the narrow-phone check without a finite fallback.
- **Fix:** Clamp a non-finite chip placement width to 390 so the desktop anchor branch runs with a finite width value. Fix commit `5f5d6a65e`.
- **Proof:** synthetic SVG mockups under `captures/card-audit-pass23/round-20/` (before and after, NOT Studio Play frames) and `proof.md`.
- **Test:** `scripts/test/test_card_pass23_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK at 7270; BETA and map copies identical.
- **Scope:** TEST ONLY, 0 Studio Play frames.

