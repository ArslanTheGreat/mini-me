# Card layout redesign - TEST ONLY proof frames

TEST ONLY: these are synthetic SVG look frames, not Studio captures. 0 Studio Play frames.

Master's order (2026-12-18): make the card bigger and wider and closer to the camera, top half a
large clear portrait of the girl edge to edge inside the frame, bottom half her name and data.

## Frames

- `card-face.svg` - the redesigned 132 x 152 card face: Hero top half (2, 2, 128 x 74) with the
  drawn girl and room for her picture, Data bottom half (2, 76, 128 x 74) with name, tier word,
  rank badge, shape token, ability and LV/BOND stat line.
- `card-view-320.svg` - detail view inside a 320 wide panel at the 320 x 400 short viewport: the
  card is 166 x 191 px and scrolls with the page, clear of the panel edges.
- `card-view-720.svg` - detail view at 720 wide: the card is 243 x 280 px above the page.
- `floating-card.svg` - the right shoulder billboard at `CARD_W_SCALE = 4.0`, offsets moved closer
  to the camera on z while still right of the shoulder and clear of the top bar and HUD.
- `fail-first.txt` - the new layout test failing against the old card before the change.

## What to look for

- The top half is almost all portrait, edge to edge inside the 2 px frame, with no title bar
  eating into the girl's face.
- The bottom half reads top to bottom: her name, tier word with rank badge and shape token, ability,
  then LV/BOND. All old data is still there and readable at 12 px or larger.
- Cards stay clear of the top bar and HUD; at 320 x 400 the card view scrolls rather than shrinking.
- No new colours, no gold, no tween; BuilderSans only; the 8 px frame shape stays one shape.

## Run 4 reconciliation (TEST ONLY)

- The run 4 lead card shrink (`LEAD_SCALE = 0.65`) is removed. The lead card keeps the full
  `CARD_W_SCALE = 4.0` big redesign size: **no lead shrink**.
- The lead offset is now `[1] = CFrame.new(8.8, 0.4, 5.4)`: further right and lower than the
  run 4 Play-cleared point (`8.4, 0.6, 4.4` with the small card), and closer to the camera on z
  than pass 39 (`5.4` stays). Cards 2 and 3 keep `(5.0, 0.9, 7.4)` and `(6.2, 0.7, 8.6)`.
- `floating-card.svg` now shows the full-size card lower right, clear of the FOLLOW THE BEAMS
  board above it and the LOST MERIDIAN portal to the left, with the top bar and HUD clear.
- `reconcile-fail-first.txt` is the failing-first log for
  `scripts/test/test_card_redesign_run4_reconcile.py` before the fix.

