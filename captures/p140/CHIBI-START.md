# The 43 chibis - starting point, 12 Dec 2026

Read from the repo, not from Studio: `src/shared/CardArt.luau`, `src/shared/CardArtIds.luau` and
`src/shared/Roster.luau`.

- **Roster rows: 44.** `CardArt.ART` names 43 girls, so the card list and the roster agree on 43.
- **0 of 43 have a painted card picture** in `CardArtIds.luau`.
- **43 of 43 have no picture**, so their card is drawn from the roster row by `CardArt.draw`.

## The 0 with a picture



## The 43 without one

`sable`, `orla`, `ines`, `brannoc`, `ysolde`, `corin`, `wrenna`, `cass`, `nell`, `ode`, `tamsin`, `rook`, `mira`, `pippa`, `bess`, `ivo`, `lune`, `sera`, `odile`, `fen`, `greta`, `pip`, `anwe`, `dora`, `tove`, `mica`, `tavi`, `hild`, `mara`, `nan`, `tobit`, `elska`, `wren`, `kit`, `sook`, `bree`, `coby`, `lyn`, `peg`, `letty`, `ria`, `june`, `ede`

## Why this matters for the job

`src/shared/Chibi.luau` (pass 105) builds every chibi from the roster row alone: two heads tall, a
0.95 head, low eyes with lashes, blush, mitten hands, style hair and a role prop. It does not read
`CardArt`. So "each chibi from her own card art" is two different jobs:

- for the 0 with a picture, the chibi can be matched to that picture: hair shape, hair
  colour, skin, cloth, eye colour and the one prop the picture shows;
- for the 43 with no picture, the card and the chibi both come from the same roster row,
  so they already agree by construction. Nothing to match, but nothing to check either.

Next step in this job: for the 0 with art, put the picture beside the chibi and list
which of the five fields (hair shape, hair colour, skin, cloth, eye) disagree. A feminine face is a
separate rule and is checked on all 43.
