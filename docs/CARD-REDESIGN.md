# Card layout redesign (pass 39)

Date: 2026-12-18
Owner: BUCK (Buffy)
Status: delivered, cloud tests only, **TEST ONLY** proof, **0 Studio Play frames**.

## Master's order

"for the card should be closer and make the card bigger and wider like be able to see the girl you
know and have data on the bottom half just image on top then name and data on bottom half"

## New layout

The card face is now **132 x 152 px** (was 96 x 140), a wider 0.868 ratio. It is drawn as a new
cover over the old hidden face in `CardArt.draw`, so all old data and old guards stay in the file.

- **Top half - Hero** at `(2, 2, 128 x 74)`: fills the inner width edge to edge inside the 2 px
  frame. The drawn portrait (`heroPortrait`) fills the whole window and the girl's uploaded
  `Hero picture` uses `ScaleType.Crop` at scale 1 x 1 when present. No title bar sits over her face.
- **Bottom half - Data** at `(2, 76, 128 x 74)`: rank-colour 2 px accent at the top, then:
  - her name at 10, 4 in 84 x 18, BuilderSansBold 16/14/13 measured, wrapped, never cut;
  - tier word at 10, 23, BuilderSans 12 in the rank colour;
  - rank badge at 98, 4 in 20 x 20 with the rank letter and edge;
  - rank shape token at 105, 25 in 10 x 10 (square, circle, triangle, diamond, ring);
  - 1 px divider at 10, 38;
  - ability name at 10, 41 in 108 x 13, BuilderSansBold 12;
  - `LV n - BOND p%` at 10, 56 in 108 x 13, BuilderSansExtraBold 12.
- Unmet cards get a redesigned veil over the cover with NOT MET and the zone name, so the old veil
  cannot be hidden under the new cover.

## Card view (`GirlCardsClient.luau`)

- `DETAIL_CARD_MAX = 260` (was 192) and the card takes `innerW * 0.62` (was 0.48).
- At 320 wide: 166 x 191 px (was 128 x 187); at 720 wide: 243 x 280 px (was 188 x 273).
- The detail card sits above `CardArt.page`, clear of the panel edges. At the **320 x 400** short
  viewport the same 166 px card stays full size and the detail panel scrolls; the card does not
  shrink under 132 px.
- Hide rules stay: reveal cinema, `HG_RevealCardOpen`, Deep Well reveal and an open edge panel win
  over the cards. The reveal box still derives its height from `CardArt.H / CardArt.W`.

## Floating shoulder card (`GirlCompanions.luau`)

- `CARD_W_SCALE = 4.0` (was 3.0), height still `CARD_W_SCALE * CardArt.H / CardArt.W`, so the
  billboard is 4.0 x 4.61 studs (was 3.0 x 4.375), bigger and wider.
- Offsets moved closer to the camera on z and kept right of the shoulder:
  `[1] = (5.4, 1.3, 5.4)`, `[2] = (5.0, 0.9, 7.4)`, `[3] = (6.2, 0.7, 8.6)` (old z 4.4 / 6.6 / 8.2).
- `cardsOn = true` stays the default, B still toggles, and `overlayOpen()` still hides the floating
  cards for reveal, cinema, Deep Well and edge panels.

## Rules kept

- Only card files and their tests: `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau`
  (BETA and map copies byte-identical).
- No touch to Boofy's 13 read-only files, `SAVE-LOCK.md`, movement source, protected `Pickaxe.luau`
  or the main BETA map mine (no mine, seams, mine lighting, mouth or seam colours).
- R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Static finish only: BuilderSans,
  neutral stone, no tween/gold/purple/rainbow, one 8 px frame shape, one `TextScaled = true` source
  line, no `UITextSizeConstraint`.
- Existing data kept: name, tier word, rank badge, shape token, ability, LV/BOND on the face; full
  ability sentence, facts and bond line on the page under the card in the detail view.
- Never save or publish; cloud tests only.

## Tests

- New: `scripts/test/test_card_layout_redesign.py` (11 tests). It failed first against the old
  source; the failing run is saved in `captures/card-redesign/fail-first.txt`.
- Updated old pin tests that named the superseded 96 x 140 face, old detail card sizes, old
  `CARD_W_SCALE = 3.0` and old offset block: `test_card_pass1_round02.py`,
  `test_card_pass1_round20.py`, `test_card_pictures.py`, `test_card_look_pass2.py`,
  `test_card_pass1_round13.py`, `test_card_pass31_round20.py`,
  `test_card_pass31_fix_companion_overlap.py`.
- Failing first: `Ran 11 tests FAILED (failures=11)` on the old card (log in `fail-first.txt`).
- After the change: focused new layout `Ran 11 tests OK`; focused card suite on merged main
  `Ran 919 tests OK (skipped=34)`; count mirror `Ran 2 tests OK` at 8368; `queue_check.py`
  `QUEUE OK`; `proof_ledger.py --check` clean (TEST ONLY 4880 rows after the 6 pass 39 rows);
  `maintain.py --check --tests 8368` consistent.
- Origin moved 10 commits while this pass ran (pickaxe feel pass 66 and its close-out). Merged at
  `5633a36c3` keeping both sides; origin changes kept, our card source and tests kept.

## Proof frames

TEST ONLY synthetic SVGs under `captures/card-redesign/`: `card-face.svg`, `card-view-320.svg`,
`card-view-720.svg`, `floating-card.svg`, note in `proof.md`, failing-first log in `fail-first.txt`.

## What Master should check in Play

1. Spawn and look right: the shoulder card is bigger/wider and closer, you can clearly see the
   girl in the top half, and the bottom half shows name, tier, rank badge/token, ability and LV/BOND.
2. Press B: cards hide; press B again: cards show. Open the collection and tap a card: the bigger
   card sits above the description page; scroll on a 320 x 400 viewport.
3. Open reveal/cinema, Deep Well reveal and an edge panel: floating cards hide behind them.
4. Check the card at spawn does not cover the FOLLOW THE BEAMS board or HUD; if it does, the offset
   can move out a little on x without changing the design.

## Run 4 reconciliation (pass 40)

Walk-around run 4 added `LEAD_SCALE = 0.65` in `GirlCompanions.luau` to clear the FOLLOW THE
BEAMS board at spawn and the Lost Meridian portal. That shrink fought the redesign order.

- **Shrink removed:** there is **no lead shrink** now. `LEAD_SCALE` and the second size pass on
  card 1 are gone; all cards use the full `CARD_W_SCALE = 4.0` with
  `CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W` (4.0 x 4.61 studs).
- **Lead offset:** `[1] = CFrame.new(8.8, 0.4, 5.4)` (was `5.4, 1.3, 5.4`). It moves the big
  card further right and lower than the run 4 Play-cleared point `(8.4, 0.6, 4.4)`, and stays
  close to the camera on z (`5.4`), right of the shoulder, clear of the top bar and HUD. Cards
  2 and 3 keep `(5.0, 0.9, 7.4)` and `(6.2, 0.7, 8.6)`.
- **Rules kept:** `cardsOn = true`, B toggle, reveal/cinema/Deep Well/edge-panel hide rules,
  BETA and map copies byte-identical, no mine or seam changes, R6 only, no R15.
- **Run 4 fixes kept:** `RusticLook`, `ToyPalette` and `DeepWell` fixes are untouched. In
  `scripts/test/test_walkaround_run4.py` only the card-scale pins changed: it checks
  `CARD_W_SCALE = 4.0`, lead offset `8.8, 0.4, 5.4`, no `LEAD_SCALE` and no `0.65`.
- **Fail-first tests:** `scripts/test/test_card_redesign_run4_reconcile.py` (5 tests) failed
  first; the log is `captures/card-redesign/reconcile-fail-first.txt`.
- **Frame note:** `captures/card-redesign/floating-card.svg` shows the full-size card lower right,
  clear of the FOLLOW THE BEAMS board above it and the LOST MERIDIAN portal to the left. TEST
  ONLY synthetic frame, 0 Studio Play frames.

