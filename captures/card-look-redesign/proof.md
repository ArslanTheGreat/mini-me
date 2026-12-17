# Card look redesign proof (pass 2, card look job)

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` was not edited.

This folder holds **synthetic mockups** drawn from the numbers in
`projects/hidden-gems-beta/src/shared/CardArt.luau` and
`projects/hidden-gems-beta/src/client/GirlCardsClient.luau`; they are not screenshots from Roblox
Studio and they do not prove in-game rendering. A real Studio Play picture on TahaLaptop is still
owed; until that picture exists this card look pass is open on the Play side.

- `card-face.svg` - the 96 x 140 card face at 4x: stone frame plate with a 2 px rim, 1 px inner
  hairline, 84 x 32 title bar, 84 x 50 art window with four static corner brackets, 84 x 14
  rarity strip with rank badge and shine line, 84 x 28 text box with ability row and `LV n - BOND p%`
  stat row, 3 px rank band and 10 x 10 shape token.
- `card-page.svg` - the framed description page that sits under the girl card in the flip view:
  name bar with rank band, ability pill, framed description box, stat strip and bond bar,
  heritage line only when present.
- `card-detail.svg` - the 320 px flip panel: full girl card above the expanded description page
  (panel 296 x 544, card 128 x 187, page 268 x 280, 8 px gap, 36 px header with CLOSE).

Checked on the repo side by `scripts/test/test_card_look_pass2.py` (research, parity, portrait
fallback, no gold/purple/rainbow/halo/animated finish, flip wiring, 320/720 layout math) plus the
existing card and UI contract tests. TEST ONLY: 0 Studio Play frames.

## What Studio Play must check on TahaLaptop

1. Collection page (CARDS) at **320 px** wide: cards read wide 96 x 140, two columns centred with
   6 px gaps, full card size, no clipped card; the binder sleeve sits behind each card and leaves a
   clean 2 px seam between mounts; the lead card rim reads brighter without using gold.
2. Collection page at **720 px** wide: cards and mounts stay clear of HUD chips, filters and bottom
   bar; text is readable at 1:1 and no card overlaps another.
3. Tap a met card: it flips open the detail panel with her full card above the expanded description
   page, an 8 px gap between them, no overlap at 320 or 720; the page shows name, ability pill,
   whole ability sentence, gem / trade / rarity facts, level and bond bar, and heritage only when
   present; CLOSE, tap outside and Escape return to the collection.
4. Card anatomy: stone frame, title bar, art window with corner brackets, rarity strip, text box
   and stat row all read; names are whole, never cut; the 22 uploaded pictures and the drawn
   fallback face are unchanged; a girl with no picture still shows her drawn face.
5. Rarity cues stay subtle: rank band, shape token, rarity word and one static shine line; no gold,
   no purple frame, no rainbow, no halo, no animated finish, one frame shape for every girl.
6. Companion card: hidden at spawn; B shows it and B hides it again; no overlap change.
7. No Output errors from `CardArt` or `GirlCardsClient` on boot, open, flip and close.
