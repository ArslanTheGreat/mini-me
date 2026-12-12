# The 43 chibis - starting point, 12 Dec 2026

Read from the repo, not from Studio: `src/shared/Roster.luau`, `src/shared/CardArt.luau` and
`src/shared/CardArtIds.luau`.

- **Roster rows: 43.** `CardArt.ART` names 43 girls, so the roster and the card list agree on 43.
- **22 of 43 have a painted card picture** in `CardArtIds.luau` (pass 118, uploaded as
  Image assets with `OpenUse`).
- **21 of 43 have no picture**, so their card is drawn from the roster row by `CardArt.draw`.

## The 22 with a picture

`anwe`, `bree`, `cass`, `corin`, `dora`, `elska`, `ines`, `ivo`, `kit`, `mica`, `mira`, `nan`, `nell`, `ode`, `odile`, `pip`, `rook`, `sera`, `tamsin`, `tobit`, `tove`, `ysolde`

## The 21 without one

`sable`, `orla`, `brannoc`, `wrenna`, `pippa`, `bess`, `lune`, `fen`, `greta`, `tavi`, `hild`, `mara`, `wren`, `sook`, `coby`, `lyn`, `peg`, `letty`, `ria`, `june`, `ede`

## Why this matters for the job

`src/shared/Chibi.luau` (pass 105) builds every chibi from the roster row alone: two heads tall, a
0.95 head, low eyes with lashes, blush, mitten hands, style hair and a role prop. It does not read
`CardArt`. So "each chibi from her own card art" is two different jobs:

- for the 22 with a picture, the chibi can be matched to that picture: hair shape, hair
  colour, skin, cloth, eye colour and the one prop the picture shows;
- for the 21 with no picture, the card and the chibi both come from the same roster row,
  so they already agree by construction. Nothing to match, but nothing to check either.

Next step in this job: for the 22 with art, put the picture beside the chibi and list
which of the five fields disagree. "Feminine face" is a separate rule and is checked on all 43.
