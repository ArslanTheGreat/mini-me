# Card redesign pass 41 - TEST ONLY proof frames

TEST ONLY: these are synthetic SVG look frames, not Studio captures. 0 Studio Play frames.
All checks are cloud source tests; no save, no publish.

Master's order (2026-12-18): "make the card longer too so we can see the image of the girl also
make it hover closer to body". Plus clean the floating backing layers, fix the met card tap
persist fault, and make collection cards read bigger on a wide screen.

## New numbers

- Card face: **132 x 200 px** (was 132 x 152), a vertical portrait ratio 0.66.
- **HERO 128 x 112** at (2, 2): the larger top portion, taller than the old 74 px hero window.
- **DATA 128 x 84** at (2, 114): name, tier, rank badge/token, ability and LV/BOND stay inside.
- `CARD_W_SCALE = 4.0`, `CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W` -> 4.0 x 6.06 studs.
- Floating offsets: lead **[1] = (4.8, -1.7, 5.8)** (was 8.8, 0.4, 5.4, distance 8.81 -> 5.09, closer
  to the shoulder); cards 2 and 3 at **(10.2, -1.0, 6.2)** and **(15.2, -1.7, 5.6)**.
- Collection: `CardArt.columns` aims for 170 px cards, cap 8 columns; cell width fills the grid
  and clamps to 220 px. Wide 1920: 8 columns x 220 px = 1802 px of 1890 (was 5 x 132 = 684 px).
  Phone 320: 2 columns x 142 px filling the 290 px grid.

## Frames

- `card-face.svg` - 132 x 200 vertical card: HERO 128 x 112 on top with headroom, DATA 128 x 84
  below with name in 84 x 32, rarity, rank badge, shape token, divider, ability and LV/BOND.
- `portrait-framing.svg` - hero portrait framing: drawn head at 0.17, 0.08, 0.66 x 0.86 (top at
  8%, bottom 94%, headroom kept); uploaded Hero picture uses Crop and is top-anchored 1 x 1.08 so
  the top of her head is not cropped; hero and data never overlap.
- `floating-card.svg` - floating shoulder cards at 1920 x 863 view: lead offset 4.8, -1.7, 5.8
  hovers closer to the body/shoulder; three cards at 4.8, -1.7, 5.8 / 10.2, -1.0, 6.2 /
  15.2, -1.7, 5.6 do not overlap; all sit below FOLLOW THE BEAMS, right of LOST MERIDIAN and
  clear of the top and bottom HUD. Backing layers hidden so only the card face shows.
- `collection-wide.svg` - 1920 wide collection: 8 columns x 220 px cards; bigger cards and less
  empty side space.
- `collection-320.svg` - 320 wide collection: 2 columns x 142 px cards filling the grid; met
  card tap now calls setParty with the server persist helper defined.
- `fail-first.txt` - the new pass 41 test log before the source changes (13 tests, 20 failures
  plus 1 error from the old card).

## Faults fixed

- Floating backing layers: `backShadow`, `backDrop` and `back` (with all corner marks, outline
  boxes, medallion and rails inside) are set `Visible = false`; only `Card holder` shows.
- Server met-card tap: BETA `projects/hidden-gems-beta/src/server/GirlCards.luau` called
  `persist(player)` in `Cards.setParty` without a local helper. Added `local function persist`
  with `saved(player)`, `Save.push(player)` and `Save.save(player)` before `setParty`; map copy
  already had the helper. Card-lane file, not one of Boofy's 13 read-only files.
- Portrait framing: head bounds changed to 0.17, 0.08, 0.66 x 0.86 with top headroom; Hero picture
  top-anchored and 1.08 tall with Crop; name measured against the real 84 x 32 row via
  `getHeroNameSize`; data rows rebudgeted inside 80 -> 84 px so nothing is clipped.

## What to look for in Play

1. Spawn and look right: card is taller and portrait, the girl is bigger and her head has room
   above it; bottom name/data are readable and not clipped.
2. Closer shoulder card: the lead card sits near the shoulder, below the FOLLOW THE BEAMS board,
   right of the Lost Meridian portal, clear of HUD; with 3 party cards none overlap.
3. Floating card has only its face: no dark rounded square, no white corner marks, no white
   outline boxes around it.
4. Collection on a wide screen: cards are bigger and fill the width with less empty space; tap
   a met Mica card and the detail opens with no server line 205 error.
5. Press B: cards hide; press B again: cards show. Reveal, cinema, Deep Well reveal and open
   edge panel hide the floating cards.
