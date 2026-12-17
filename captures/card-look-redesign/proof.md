# Card look redesign proof (pass 230)

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` was not edited.

This folder holds two **synthetic mockups** drawn from the numbers in
`projects/hidden-gems-beta/src/shared/CardArt.luau`; they are not screenshots from Roblox Studio
and they do not prove in-game rendering.

- `card-face.svg` — the redesigned gem girl card face at 4x (72 x 130 design size): stone frame
  plate with a 2 px rim, art window 60 x 56 at 6, 6, rank edge band and shape token, name bar,
  rarity strip, stat strip.
- `card-page.svg` — the expanded description page that sits under the girl card: name bar with
  rank band, ability pill, framed description box, stat strip (gem/trade/rank and level/bond),
  heritage line.

Checked on the repo side by `scripts/test/test_card_look_redesign.py`, `scripts/test/test_card_plate.py`,
`scripts/test/test_card_pictures.py` and `scripts/test/test_ui_contract.py` (source only).

## What Studio Play must check on TahaLaptop

1. Collection page (CARDS): every card shows the stone frame, art window, name bar, rarity strip
   and stat strip; names are whole, never cut; cards are full 72 x 130 in a narrow panel and drop
   to two columns, never smaller.
2. Mica Vale card at 320 px phone width: frame weight and the three bars read clearly; the girl
   portrait and the 22 uploaded pictures are unchanged; a girl with no picture still shows her
   drawn fallback face.
3. Rarity cues: Rough square / Polished circle / Lustrous triangle / Radiant diamond / Prism ring
   in the rank colour, with the rarity word in the strip; no gold, no purple frame, no rainbow,
   no halo, same rounded frame shape for every girl.
4. Reveal card and the description page under a girl card: name bar, ability pill, description
   box and stat strip read without overlap; level and bond show when the caller passes them.
5. Companion card: hidden at spawn; B shows it and B hides it again; no overlap change.
6. No Output errors from `CardArt` on boot.
