# Card Text Audit — Pass 79

Base: Card Audit Pass 78 (`e8859a485`). Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround, Roster and the shared CloseButton and HudLayout labels they call. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No layout, size, colour or font was changed.

Every string in this audit was taken from the real Luau source, not from a doc. The checker is `scripts/test/card_text_audit.py`; rebuild this report with `python3 scripts/test/card_text_audit.py --write`.

## Inventory from real code

| Category | Count | Source |
|---|---:|---|
| Girls: names, ability names, ability sentences, look sentences | 43 each | `Roster.luau` ROWS and COLOURS |
| Rarity names | 5 | `Roster.tiers` |
| Family names | 6 | `Roster.families` |
| Role words | 6 | `Roster.luau` ROWS |
| Zone names | 6 | `Roster.zones` |
| Heritage labels | 43 | `Roster.luau` COLOURS |
| Stat lines and locked stat words | 74 | `CardArt.luau` stat formats |
| Fixed on-screen labels | 19 | `CardArt.luau`, `GirlCardsClient.luau`, `CloseButton.luau`, `HudLayout.luau` |
| Error and status lines | 9 | `GirlCards.luau` |
| Dynamic rendered strings | 370 | templates and Roster data |
| All player-visible strings collected | 431 | real code above |
| 43 look sentences | 43 | computed from real Roster look data (name, role, rarity, hair, skin, cloth, family) |

Console print tags `[CardArt]`, `[Cards]`, `[Find]` and `[Ground]` are checked separately. They are developer console lines, not player screen strings.

## Problem class: Spelling

| Check | Result | Detail |
|---|---|---|
| Unknown or misspelled words in all player-visible strings | PASS | 0 faults; checker flags recieve and teh |
| Roster names, families, roles, abilities and look sentences | PASS | all 43 rows use the Roster word list |
| Checker catches typos | PASS | `spelling_faults(["recieve the card", "teh card"])` flags both |

## Problem class: Placeholder or debug word

| Check | Result | Detail |
|---|---|---|
| Debug words (TODO, FIXME, debug, placeholder, lorem, test) on screen | PASS | 0 faults |
| Raw format or nil markers (%s, %d, %%, nil, NaN, inf, true, false) on screen | PASS | none reach the screen |
| Deliberate locked marks (?, ? ? ?, LOCKED, HIDDEN) | PASS | only on locked cards; no debug words |
| Console tags | PASS | [CardArt], [Cards], [Find], [Ground] appear only in print() calls, never in screen strings |

## Problem class: Roster data match

| Check | Result | Detail |
|---|---|---|
| Rarity names match Roster.tiers and rank letters | PASS | 0 faults |
| Family names match Roster.families | PASS | 6 families |
| Ability name and sentence split on the first colon | PASS | 43 of 43 rows have Name: sentence. |
| Names, ids, abilities and look sentences unique | PASS | 43 unique each |
| Look sentences match real Roster look data | PASS | 43 of 43 |

## Problem class: Mixed style

| Check | Result | Detail |
|---|---|---|
| Plain label faults in lane | PASS | 0 left; plain label fixes are listed below |
| Zone names start with a capital letter | PASS | Mine mouth and Bottom of the mine fixed |
| Heritage Black and White capitalization | PASS | Mixed, Black and White in five rows |
| Status line full stop | PASS | Cards already started. fixed |
| Taste calls left for Arslan | OPEN | table below; no taste change made |

## Problem class: Nil or empty

| Check | Result | Detail |
|---|---|---|
| Empty or nil text that can reach the screen | PASS | 0 faults |
| Missing or blank ability | PASS | card face and page pill show Ability; sentence shows No ability recorded. |
| Missing or whitespace name | PASS | page heading shows Unknown girl; card face and chip show ? |
| Locked page and face values | PASS | NOT MET, LOCKED, HIDDEN, ? ? ?, LV ? - BOND ?% are non-empty |
| FindTruth world label nil rarity | PASS | falls back to ? so the line never ends in a blank |

## Problem class: 320 px fit

Measure: card_pass45_pin.text_width: conservative BuilderSans advance estimate (narrow 3.1, wide 8.8, upper 7.0, space/dash 3.4, other 5.6 units at 12 px, x1.06 bold), used by existing card fit tests. 320 px wide; detail page 268 x 280; card face 132 x 200; box widths read from CardArt.luau and GirlCardsClient.luau. Wrapped boxes use the same width and a 1.2 line-height estimate.

| Fit check | Result | Detail |
|---|---|---|
| Player-visible fit rows measured | PASS | 922 rows |
| Single-line rows that clip at 320 px | PASS | 0 clipped |
| Ability sentence box | PASS | 43 of 43 wrap to 1 or 2 lines inside 219.8 x 95.2 px; 0 clip |
| 43 look sentences | N/A | 43 look sentences are not drawn on the phone; they are artist contract lines |
| Worst name on card face | PASS | Rook Halloway auto-shrinks to 13 px, 81.9 px of 84 px |
| Worst facts line on page | PASS | Radiant  -  light-bearer  -  Lustrous is 205.2 px of 219.8 px |
| Worst zone name on locked face | PASS | Cutting House bench is 118.6 px of 132 px |

### Wrap or clip list

clipped: 0. Wrapped ability sentences (18 of 43) fit two lines inside the page box:

| Girl | Wrapped lines | Context |
|---|---:|---|
| sable | 2 | page ability sentence (wrapped box) |
| orla | 2 | page ability sentence (wrapped box) |
| ines | 2 | page ability sentence (wrapped box) |
| brannoc | 2 | page ability sentence (wrapped box) |
| ysolde | 2 | page ability sentence (wrapped box) |
| corin | 2 | page ability sentence (wrapped box) |
| wrenna | 2 | page ability sentence (wrapped box) |
| cass | 2 | page ability sentence (wrapped box) |
| nell | 2 | page ability sentence (wrapped box) |
| ode | 2 | page ability sentence (wrapped box) |
| rook | 2 | page ability sentence (wrapped box) |
| mira | 2 | page ability sentence (wrapped box) |
| lune | 2 | page ability sentence (wrapped box) |
| pip | 2 | page ability sentence (wrapped box) |
| tove | 2 | page ability sentence (wrapped box) |
| mica | 2 | page ability sentence (wrapped box) |
| tavi | 2 | page ability sentence (wrapped box) |
| wren | 2 | page ability sentence (wrapped box) |

### Every measured string

| # | String | Category | Context | Size px | Box px | Width px | One line | Lines | Result |
|---:|---|---|---|---:|---|---:|---|---:|---|
| 1 | Sable Vane | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 76.0 | yes | 1 | fits |
| 2 | Sable Vane | name | page heading | 16 | 219.8 x 23.8 | 76.0 | yes | 1 | fits |
| 3 | Sable Vane | name | finder prompt | 14 | 240.0 x 36 | 66.5 | yes | 1 | fits |
| 4 | SABLE VANE | name | cinema name (upper) | 23 | 288.0 x 68 | 134.3 | yes | 1 | fits |
| 5 | Take Sable Vane - S Prism | ui | find prompt | 14 | 240.0 x 36 | 161.4 | yes | 1 | fits |
| 6 | New card: Sable Vane  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 172.5 | yes | 1 | fits |
| 7 | CARD - Sable Vane | ui | detail title | 12 | 166 x 27 | 96.9 | yes | 1 | fits |
| 8 | Nightglass | ability_name | card face ability name | 14 | 108.0 x 15 | 64.8 | yes | 1 | fits |
| 9 | Nightglass | ability_name | page ability pill | 14 | 146.2 x 22.2 | 64.8 | yes | 1 | fits |
| 10 | Nightglass: bends the lamp light so seams show through rock. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 358.2 | no | 2 | wraps |
| 11 | Umbra  -  light-bearer  -  Prism | facts | page facts line | 14 | 219.8 x 22.4 | 180.0 | yes | 1 | fits |
| 12 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 13 | LV 9 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 14 | LV 9 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 15 | LV 9 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 16 | LV 9 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 17 | LV 9 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 18 | LV 9 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 19 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 20 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 21 | Orla Quill | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 65.4 | yes | 1 | fits |
| 22 | Orla Quill | name | page heading | 16 | 219.8 x 23.8 | 65.4 | yes | 1 | fits |
| 23 | Orla Quill | name | finder prompt | 14 | 240.0 x 36 | 57.3 | yes | 1 | fits |
| 24 | ORLA QUILL | name | cinema name (upper) | 23 | 288.0 x 68 | 126.4 | yes | 1 | fits |
| 25 | Take Orla Quill - S Prism | ui | find prompt | 14 | 240.0 x 36 | 152.1 | yes | 1 | fits |
| 26 | New card: Orla Quill  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 163.2 | yes | 1 | fits |
| 27 | CARD - Orla Quill | ui | detail title | 12 | 166 x 27 | 88.9 | yes | 1 | fits |
| 28 | Dawn Quill | ability_name | card face ability name | 14 | 108.0 x 15 | 64.3 | yes | 1 | fits |
| 29 | Dawn Quill | ability_name | page ability pill | 14 | 146.2 x 22.2 | 64.3 | yes | 1 | fits |
| 30 | Dawn Quill: mends the party every time a seam is cut. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 314.9 | no | 2 | wraps |
| 31 | Radiant  -  healer  -  Prism | facts | page facts line | 14 | 219.8 x 22.4 | 152.7 | yes | 1 | fits |
| 32 | White, Irish pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 94.4 | yes | 1 | fits |
| 33 | LV 9 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 34 | LV 9 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 35 | LV 9 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 36 | LV 9 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 37 | LV 9 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 38 | LV 9 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 39 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 40 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 41 | Ines Marrow | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 77.9 | yes | 1 | fits |
| 42 | Ines Marrow | name | page heading | 16 | 219.8 x 23.8 | 89.0 | yes | 1 | fits |
| 43 | Ines Marrow | name | finder prompt | 14 | 240.0 x 36 | 77.9 | yes | 1 | fits |
| 44 | INES MARROW | name | cinema name (upper) | 23 | 288.0 x 68 | 147.9 | yes | 1 | fits |
| 45 | Take Ines Marrow - A Radiant | ui | find prompt | 14 | 240.0 x 36 | 182.7 | yes | 1 | fits |
| 46 | New card: Ines Marrow  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 183.9 | yes | 1 | fits |
| 47 | CARD - Ines Marrow | ui | detail title | 12 | 166 x 27 | 106.6 | yes | 1 | fits |
| 48 | Hot Chisel | ability_name | card face ability name | 14 | 108.0 x 15 | 63.4 | yes | 1 | fits |
| 49 | Hot Chisel | ability_name | page ability pill | 14 | 146.2 x 22.2 | 63.4 | yes | 1 | fits |
| 50 | Hot Chisel: every third cut splits two seams. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 263.9 | no | 2 | wraps |
| 51 | Ember  -  cutter  -  Radiant | facts | page facts line | 14 | 219.8 x 22.4 | 158.5 | yes | 1 | fits |
| 52 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 53 | LV 7 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 54 | LV 7 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 55 | LV 7 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 56 | LV 7 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 57 | LV 7 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 58 | LV 7 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 59 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 60 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 61 | Brannoc Wisp | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 82.6 | yes | 1 | fits |
| 62 | Brannoc Wisp | name | page heading | 16 | 219.8 x 23.8 | 94.4 | yes | 1 | fits |
| 63 | Brannoc Wisp | name | finder prompt | 14 | 240.0 x 36 | 82.6 | yes | 1 | fits |
| 64 | BRANNOC WISP | name | cinema name (upper) | 23 | 288.0 x 68 | 158.5 | yes | 1 | fits |
| 65 | Take Brannoc Wisp - A Radiant | ui | find prompt | 14 | 240.0 x 36 | 187.4 | yes | 1 | fits |
| 66 | New card: Brannoc Wisp  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 188.6 | yes | 1 | fits |
| 67 | CARD - Brannoc Wisp | ui | detail title | 12 | 166 x 27 | 110.7 | yes | 1 | fits |
| 68 | Long Sight | ability_name | card face ability name | 14 | 108.0 x 15 | 66.5 | yes | 1 | fits |
| 69 | Long Sight | ability_name | page ability pill | 14 | 146.2 x 22.2 | 66.5 | yes | 1 | fits |
| 70 | Long Sight: the next find glows through walls. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 270.4 | no | 2 | wraps |
| 71 | Gale  -  scout  -  Radiant | facts | page facts line | 14 | 219.8 x 22.4 | 138.8 | yes | 1 | fits |
| 72 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 73 | LV 7 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 74 | LV 7 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 75 | LV 7 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 76 | LV 7 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 77 | LV 7 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 78 | LV 7 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 79 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 80 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 81 | Ysolde Fen | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 76.0 | yes | 1 | fits |
| 82 | Ysolde Fen | name | page heading | 16 | 219.8 x 23.8 | 76.0 | yes | 1 | fits |
| 83 | Ysolde Fen | name | finder prompt | 14 | 240.0 x 36 | 66.5 | yes | 1 | fits |
| 84 | YSOLDE FEN | name | cinema name (upper) | 23 | 288.0 x 68 | 134.3 | yes | 1 | fits |
| 85 | Take Ysolde Fen - A Radiant | ui | find prompt | 14 | 240.0 x 36 | 171.3 | yes | 1 | fits |
| 86 | New card: Ysolde Fen  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 172.5 | yes | 1 | fits |
| 87 | CARD - Ysolde Fen | ui | detail title | 12 | 166 x 27 | 96.9 | yes | 1 | fits |
| 88 | Root Tonic | ability_name | card face ability name | 14 | 108.0 x 15 | 66.5 | yes | 1 | fits |
| 89 | Root Tonic | ability_name | page ability pill | 14 | 146.2 x 22.2 | 66.5 | yes | 1 | fits |
| 90 | Root Tonic: a cut taken in a fight heals you. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 253.5 | no | 2 | wraps |
| 91 | Verdant  -  healer  -  Radiant | facts | page facts line | 14 | 219.8 x 22.4 | 165.0 | yes | 1 | fits |
| 92 | Mixed, Black and White | heritage | page heritage line | 14 | 219.8 x 14.0 | 132.4 | yes | 1 | fits |
| 93 | LV 7 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 94 | LV 7 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 95 | LV 7 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 96 | LV 7 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 97 | LV 7 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 98 | LV 7 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 99 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 100 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 101 | Corin Slate | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 80.4 | yes | 1 | fits |
| 102 | Corin Slate | name | page heading | 16 | 219.8 x 23.8 | 80.4 | yes | 1 | fits |
| 103 | Corin Slate | name | finder prompt | 14 | 240.0 x 36 | 70.4 | yes | 1 | fits |
| 104 | CORIN SLATE | name | cinema name (upper) | 23 | 288.0 x 68 | 140.6 | yes | 1 | fits |
| 105 | Take Corin Slate - A Radiant | ui | find prompt | 14 | 240.0 x 36 | 175.1 | yes | 1 | fits |
| 106 | New card: Corin Slate  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 176.3 | yes | 1 | fits |
| 107 | CARD - Corin Slate | ui | detail title | 12 | 166 x 27 | 100.2 | yes | 1 | fits |
| 108 | Tide Wall | ability_name | card face ability name | 14 | 108.0 x 15 | 55.7 | yes | 1 | fits |
| 109 | Tide Wall | ability_name | page ability pill | 14 | 146.2 x 22.2 | 55.7 | yes | 1 | fits |
| 110 | Tide Wall: one hit a minute is turned away. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 247.1 | no | 2 | wraps |
| 111 | Tide  -  guard  -  Radiant | facts | page facts line | 14 | 219.8 x 22.4 | 138.8 | yes | 1 | fits |
| 112 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 113 | LV 7 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 114 | LV 7 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 115 | LV 7 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 116 | LV 7 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 117 | LV 7 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 118 | LV 7 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 119 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 120 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 121 | Wrenna Pike | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 75.7 | yes | 1 | fits |
| 122 | Wrenna Pike | name | page heading | 16 | 219.8 x 23.8 | 86.5 | yes | 1 | fits |
| 123 | Wrenna Pike | name | finder prompt | 14 | 240.0 x 36 | 75.7 | yes | 1 | fits |
| 124 | WRENNA PIKE | name | cinema name (upper) | 23 | 288.0 x 68 | 144.2 | yes | 1 | fits |
| 125 | Take Wrenna Pike - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 190.4 | yes | 1 | fits |
| 126 | New card: Wrenna Pike  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 181.7 | yes | 1 | fits |
| 127 | CARD - Wrenna Pike | ui | detail title | 12 | 166 x 27 | 104.7 | yes | 1 | fits |
| 128 | Quick Ear | ability_name | card face ability name | 14 | 108.0 x 15 | 59.6 | yes | 1 | fits |
| 129 | Quick Ear | ability_name | page ability pill | 14 | 146.2 x 22.2 | 59.6 | yes | 1 | fits |
| 130 | Quick Ear: creatures show on the map sooner. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 269.0 | no | 2 | wraps |
| 131 | Tide  -  scout  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 148.3 | yes | 1 | fits |
| 132 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 133 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 134 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 135 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 136 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 137 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 138 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 139 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 140 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 141 | Cass Loom | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 76.2 | yes | 1 | fits |
| 142 | Cass Loom | name | page heading | 16 | 219.8 x 23.8 | 76.2 | yes | 1 | fits |
| 143 | Cass Loom | name | finder prompt | 14 | 240.0 x 36 | 66.7 | yes | 1 | fits |
| 144 | CASS LOOM | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 145 | Take Cass Loom - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 181.4 | yes | 1 | fits |
| 146 | New card: Cass Loom  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 172.6 | yes | 1 | fits |
| 147 | CARD - Cass Loom | ui | detail title | 12 | 166 x 27 | 97.0 | yes | 1 | fits |
| 148 | Full Sack | ability_name | card face ability name | 14 | 108.0 x 15 | 56.5 | yes | 1 | fits |
| 149 | Full Sack | ability_name | page ability pill | 14 | 146.2 x 22.2 | 56.5 | yes | 1 | fits |
| 150 | Full Sack: carry twelve more shards before you slow. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 313.4 | no | 2 | wraps |
| 151 | Ember  -  hauler  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 165.1 | yes | 1 | fits |
| 152 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 153 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 154 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 155 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 156 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 157 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 158 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 159 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 160 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 161 | Nell Farrow | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 74.3 | yes | 1 | fits |
| 162 | Nell Farrow | name | page heading | 16 | 219.8 x 23.8 | 84.9 | yes | 1 | fits |
| 163 | Nell Farrow | name | finder prompt | 14 | 240.0 x 36 | 74.3 | yes | 1 | fits |
| 164 | NELL FARROW | name | cinema name (upper) | 23 | 288.0 x 68 | 152.2 | yes | 1 | fits |
| 165 | Take Nell Farrow - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 189.1 | yes | 1 | fits |
| 166 | New card: Nell Farrow  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 180.3 | yes | 1 | fits |
| 167 | CARD - Nell Farrow | ui | detail title | 12 | 166 x 27 | 103.6 | yes | 1 | fits |
| 168 | Green Hand | ability_name | card face ability name | 14 | 108.0 x 15 | 69.6 | yes | 1 | fits |
| 169 | Green Hand | ability_name | page ability pill | 14 | 146.2 x 22.2 | 69.6 | yes | 1 | fits |
| 170 | Green Hand: seams near roots cut faster. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 245.0 | no | 2 | wraps |
| 171 | Verdant  -  cutter  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 177.3 | yes | 1 | fits |
| 172 | Mixed, Black and White | heritage | page heritage line | 14 | 219.8 x 14.0 | 132.4 | yes | 1 | fits |
| 173 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 174 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 175 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 176 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 177 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 178 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 179 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 180 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 181 | Ode Ashby | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 71.7 | yes | 1 | fits |
| 182 | Ode Ashby | name | page heading | 16 | 219.8 x 23.8 | 71.7 | yes | 1 | fits |
| 183 | Ode Ashby | name | finder prompt | 14 | 240.0 x 36 | 62.7 | yes | 1 | fits |
| 184 | ODE ASHBY | name | cinema name (upper) | 23 | 288.0 x 68 | 120.1 | yes | 1 | fits |
| 185 | Take Ode Ashby - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 177.5 | yes | 1 | fits |
| 186 | New card: Ode Ashby  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 168.7 | yes | 1 | fits |
| 187 | CARD - Ode Ashby | ui | detail title | 12 | 166 x 27 | 93.6 | yes | 1 | fits |
| 188 | Light Step | ability_name | card face ability name | 14 | 108.0 x 15 | 66.5 | yes | 1 | fits |
| 189 | Light Step | ability_name | page ability pill | 14 | 146.2 x 22.2 | 66.5 | yes | 1 | fits |
| 190 | Light Step: quiet feet, nothing startles. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 236.1 | no | 2 | wraps |
| 191 | Gale  -  scout  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 148.3 | yes | 1 | fits |
| 192 | South Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 69.3 | yes | 1 | fits |
| 193 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 194 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 195 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 196 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 197 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 198 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 199 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 200 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 201 | Tamsin Vell | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 81.4 | yes | 1 | fits |
| 202 | Tamsin Vell | name | page heading | 16 | 219.8 x 23.8 | 81.4 | yes | 1 | fits |
| 203 | Tamsin Vell | name | finder prompt | 14 | 240.0 x 36 | 71.2 | yes | 1 | fits |
| 204 | TAMSIN VELL | name | cinema name (upper) | 23 | 288.0 x 68 | 144.2 | yes | 1 | fits |
| 205 | Take Tamsin Vell - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 186.0 | yes | 1 | fits |
| 206 | New card: Tamsin Vell  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 177.2 | yes | 1 | fits |
| 207 | CARD - Tamsin Vell | ui | detail title | 12 | 166 x 27 | 100.9 | yes | 1 | fits |
| 208 | Shade Guard | ability_name | card face ability name | 14 | 108.0 x 15 | 76.5 | yes | 1 | fits |
| 209 | Shade Guard | ability_name | page ability pill | 14 | 146.2 x 22.2 | 76.5 | yes | 1 | fits |
| 210 | Shade Guard: the dark deals less. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 192.6 | yes | 1 | fits |
| 211 | Umbra  -  guard  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 161.5 | yes | 1 | fits |
| 212 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 213 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 214 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 215 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 216 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 217 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 218 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 219 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 220 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 221 | Rook Halloway | name | card face name (auto 13 px) | 13 | 84.0 x 32.0 | 81.9 | yes | 1 | fits |
| 222 | Rook Halloway | name | page heading | 16 | 219.8 x 23.8 | 100.8 | yes | 1 | fits |
| 223 | Rook Halloway | name | finder prompt | 14 | 240.0 x 36 | 88.2 | yes | 1 | fits |
| 224 | ROOK HALLOWAY | name | cinema name (upper) | 23 | 288.0 x 68 | 180.6 | yes | 1 | fits |
| 225 | Take Rook Halloway - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 202.9 | yes | 1 | fits |
| 226 | New card: Rook Halloway  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 194.2 | yes | 1 | fits |
| 227 | CARD - Rook Halloway | ui | detail title | 12 | 166 x 27 | 115.4 | yes | 1 | fits |
| 228 | Lamp Hand | ability_name | card face ability name | 14 | 108.0 x 15 | 66.7 | yes | 1 | fits |
| 229 | Lamp Hand | ability_name | page ability pill | 14 | 146.2 x 22.2 | 66.7 | yes | 1 | fits |
| 230 | Lamp Hand: your lamp reaches further. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 229.1 | no | 2 | wraps |
| 231 | Radiant  -  light-bearer  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 205.2 | yes | 1 | fits |
| 232 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 233 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 234 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 235 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 236 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 237 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 238 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 239 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 240 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 241 | Mira Sedge | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 78.6 | yes | 1 | fits |
| 242 | Mira Sedge | name | page heading | 16 | 219.8 x 23.8 | 78.6 | yes | 1 | fits |
| 243 | Mira Sedge | name | finder prompt | 14 | 240.0 x 36 | 68.8 | yes | 1 | fits |
| 244 | MIRA SEDGE | name | cinema name (upper) | 23 | 288.0 x 68 | 130.0 | yes | 1 | fits |
| 245 | Take Mira Sedge - B Lustrous | ui | find prompt | 14 | 240.0 x 36 | 183.5 | yes | 1 | fits |
| 246 | New card: Mira Sedge  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 174.7 | yes | 1 | fits |
| 247 | CARD - Mira Sedge | ui | detail title | 12 | 166 x 27 | 98.8 | yes | 1 | fits |
| 248 | Salt Cloth | ability_name | card face ability name | 14 | 108.0 x 15 | 63.4 | yes | 1 | fits |
| 249 | Salt Cloth | ability_name | page ability pill | 14 | 146.2 x 22.2 | 63.4 | yes | 1 | fits |
| 250 | Salt Cloth: bandages work in the wet. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 220.4 | no | 2 | wraps |
| 251 | Tide  -  healer  -  Lustrous | facts | page facts line | 14 | 219.8 x 22.4 | 151.9 | yes | 1 | fits |
| 252 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 253 | LV 5 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 254 | LV 5 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 255 | LV 5 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 256 | LV 5 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 257 | LV 5 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 258 | LV 5 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 259 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 260 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 261 | Pippa Posy | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 76.0 | yes | 1 | fits |
| 262 | Pippa Posy | name | page heading | 16 | 219.8 x 23.8 | 76.0 | yes | 1 | fits |
| 263 | Pippa Posy | name | finder prompt | 14 | 240.0 x 36 | 66.5 | yes | 1 | fits |
| 264 | PIPPA POSY | name | cinema name (upper) | 23 | 288.0 x 68 | 126.4 | yes | 1 | fits |
| 265 | Take Pippa Posy - C Polished | ui | find prompt | 14 | 240.0 x 36 | 175.1 | yes | 1 | fits |
| 266 | New card: Pippa Posy  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 172.5 | yes | 1 | fits |
| 267 | CARD - Pippa Posy | ui | detail title | 12 | 166 x 27 | 96.9 | yes | 1 | fits |
| 268 | Brave Stand | ability_name | card face ability name | 14 | 108.0 x 15 | 76.5 | yes | 1 | fits |
| 269 | Brave Stand | ability_name | page ability pill | 14 | 146.2 x 22.2 | 76.5 | yes | 1 | fits |
| 270 | Brave Stand: fights give more bond. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 209.4 | yes | 1 | fits |
| 271 | Radiant  -  guard  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 162.0 | yes | 1 | fits |
| 272 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 273 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 274 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 275 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 276 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 277 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 278 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 279 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 280 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 281 | Bess Crag | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 71.7 | yes | 1 | fits |
| 282 | Bess Crag | name | page heading | 16 | 219.8 x 23.8 | 71.7 | yes | 1 | fits |
| 283 | Bess Crag | name | finder prompt | 14 | 240.0 x 36 | 62.7 | yes | 1 | fits |
| 284 | BESS CRAG | name | cinema name (upper) | 23 | 288.0 x 68 | 120.1 | yes | 1 | fits |
| 285 | Take Bess Crag - C Polished | ui | find prompt | 14 | 240.0 x 36 | 171.3 | yes | 1 | fits |
| 286 | New card: Bess Crag  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 168.7 | yes | 1 | fits |
| 287 | CARD - Bess Crag | ui | detail title | 12 | 166 x 27 | 93.6 | yes | 1 | fits |
| 288 | Sure Blow | ability_name | card face ability name | 14 | 108.0 x 15 | 63.6 | yes | 1 | fits |
| 289 | Sure Blow | ability_name | page ability pill | 14 | 146.2 x 22.2 | 63.6 | yes | 1 | fits |
| 290 | Sure Blow: a missed swing still chips. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 219.0 | yes | 1 | fits |
| 291 | Ember  -  cutter  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 162.2 | yes | 1 | fits |
| 292 | White, freckled | heritage | page heritage line | 14 | 219.8 x 14.0 | 90.1 | yes | 1 | fits |
| 293 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 294 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 295 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 296 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 297 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 298 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 299 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 300 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 301 | Ivo Penn | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 58.2 | yes | 1 | fits |
| 302 | Ivo Penn | name | page heading | 16 | 219.8 x 23.8 | 58.2 | yes | 1 | fits |
| 303 | Ivo Penn | name | finder prompt | 14 | 240.0 x 36 | 51.0 | yes | 1 | fits |
| 304 | IVO PENN | name | cinema name (upper) | 23 | 288.0 x 68 | 97.9 | yes | 1 | fits |
| 305 | Take Ivo Penn - C Polished | ui | find prompt | 14 | 240.0 x 36 | 159.5 | yes | 1 | fits |
| 306 | New card: Ivo Penn  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 156.9 | yes | 1 | fits |
| 307 | CARD - Ivo Penn | ui | detail title | 12 | 166 x 27 | 83.5 | yes | 1 | fits |
| 308 | Brace | ability_name | card face ability name | 14 | 108.0 x 15 | 36.4 | yes | 1 | fits |
| 309 | Brace | ability_name | page ability pill | 14 | 146.2 x 22.2 | 36.4 | yes | 1 | fits |
| 310 | Brace: stands against a shove. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 177.2 | yes | 1 | fits |
| 311 | Tide  -  guard  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 142.4 | yes | 1 | fits |
| 312 | Middle Eastern | heritage | page heritage line | 14 | 219.8 x 14.0 | 88.1 | yes | 1 | fits |
| 313 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 314 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 315 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 316 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 317 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 318 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 319 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 320 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 321 | Lune Mock | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 74.2 | yes | 1 | fits |
| 322 | Lune Mock | name | page heading | 16 | 219.8 x 23.8 | 74.2 | yes | 1 | fits |
| 323 | Lune Mock | name | finder prompt | 14 | 240.0 x 36 | 64.9 | yes | 1 | fits |
| 324 | LUNE MOCK | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 325 | Take Lune Mock - C Polished | ui | find prompt | 14 | 240.0 x 36 | 173.5 | yes | 1 | fits |
| 326 | New card: Lune Mock  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 170.9 | yes | 1 | fits |
| 327 | CARD - Lune Mock | ui | detail title | 12 | 166 x 27 | 95.5 | yes | 1 | fits |
| 328 | Soft Fall | ability_name | card face ability name | 14 | 108.0 x 15 | 56.5 | yes | 1 | fits |
| 329 | Soft Fall | ability_name | page ability pill | 14 | 146.2 x 22.2 | 56.5 | yes | 1 | fits |
| 330 | Soft Fall: dropped ore never scatters. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 225.3 | no | 2 | wraps |
| 331 | Verdant  -  hauler  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 168.6 | yes | 1 | fits |
| 332 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 333 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 334 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 335 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 336 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 337 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 338 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 339 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 340 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 341 | Sera Thistle | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 77.3 | yes | 1 | fits |
| 342 | Sera Thistle | name | page heading | 16 | 219.8 x 23.8 | 88.3 | yes | 1 | fits |
| 343 | Sera Thistle | name | finder prompt | 14 | 240.0 x 36 | 77.3 | yes | 1 | fits |
| 344 | SERA THISTLE | name | cinema name (upper) | 23 | 288.0 x 68 | 154.8 | yes | 1 | fits |
| 345 | Take Sera Thistle - C Polished | ui | find prompt | 14 | 240.0 x 36 | 185.9 | yes | 1 | fits |
| 346 | New card: Sera Thistle  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 183.3 | yes | 1 | fits |
| 347 | CARD - Sera Thistle | ui | detail title | 12 | 166 x 27 | 106.1 | yes | 1 | fits |
| 348 | Wind Read | ability_name | card face ability name | 14 | 108.0 x 15 | 61.8 | yes | 1 | fits |
| 349 | Wind Read | ability_name | page ability pill | 14 | 146.2 x 22.2 | 61.8 | yes | 1 | fits |
| 350 | Wind Read: cave air warns of a drop. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 212.2 | yes | 1 | fits |
| 351 | Gale  -  scout  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 142.4 | yes | 1 | fits |
| 352 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 353 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 354 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 355 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 356 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 357 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 358 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 359 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 360 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 361 | Odile Nett | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 72.5 | yes | 1 | fits |
| 362 | Odile Nett | name | page heading | 16 | 219.8 x 23.8 | 72.5 | yes | 1 | fits |
| 363 | Odile Nett | name | finder prompt | 14 | 240.0 x 36 | 63.4 | yes | 1 | fits |
| 364 | ODILE NETT | name | cinema name (upper) | 23 | 288.0 x 68 | 126.4 | yes | 1 | fits |
| 365 | Take Odile Nett - C Polished | ui | find prompt | 14 | 240.0 x 36 | 172.0 | yes | 1 | fits |
| 366 | New card: Odile Nett  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 169.4 | yes | 1 | fits |
| 367 | CARD - Odile Nett | ui | detail title | 12 | 166 x 27 | 94.2 | yes | 1 | fits |
| 368 | Quiet Cut | ability_name | card face ability name | 14 | 108.0 x 15 | 59.6 | yes | 1 | fits |
| 369 | Quiet Cut | ability_name | page ability pill | 14 | 146.2 x 22.2 | 59.6 | yes | 1 | fits |
| 370 | Quiet Cut: a cut makes no sound. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 189.8 | yes | 1 | fits |
| 371 | Umbra  -  cutter  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 162.2 | yes | 1 | fits |
| 372 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 373 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 374 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 375 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 376 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 377 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 378 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 379 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 380 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 381 | Fen Marlowe | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 79.6 | yes | 1 | fits |
| 382 | Fen Marlowe | name | page heading | 16 | 219.8 x 23.8 | 91.0 | yes | 1 | fits |
| 383 | Fen Marlowe | name | finder prompt | 14 | 240.0 x 36 | 79.6 | yes | 1 | fits |
| 384 | FEN MARLOWE | name | cinema name (upper) | 23 | 288.0 x 68 | 155.8 | yes | 1 | fits |
| 385 | Take Fen Marlowe - C Polished | ui | find prompt | 14 | 240.0 x 36 | 188.2 | yes | 1 | fits |
| 386 | New card: Fen Marlowe  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 185.6 | yes | 1 | fits |
| 387 | CARD - Fen Marlowe | ui | detail title | 12 | 166 x 27 | 108.1 | yes | 1 | fits |
| 388 | Warm Cup | ability_name | card face ability name | 14 | 108.0 x 15 | 62.0 | yes | 1 | fits |
| 389 | Warm Cup | ability_name | page ability pill | 14 | 146.2 x 22.2 | 62.0 | yes | 1 | fits |
| 390 | Warm Cup: rest heals a little more. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 206.5 | yes | 1 | fits |
| 391 | Radiant  -  healer  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 165.7 | yes | 1 | fits |
| 392 | Mixed, Black and White | heritage | page heritage line | 14 | 219.8 x 14.0 | 132.4 | yes | 1 | fits |
| 393 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 394 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 395 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 396 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 397 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 398 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 399 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 400 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 401 | Greta Sorrel | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 80.4 | yes | 1 | fits |
| 402 | Greta Sorrel | name | page heading | 16 | 219.8 x 23.8 | 91.9 | yes | 1 | fits |
| 403 | Greta Sorrel | name | finder prompt | 14 | 240.0 x 36 | 80.4 | yes | 1 | fits |
| 404 | GRETA SORREL | name | cinema name (upper) | 23 | 288.0 x 68 | 162.7 | yes | 1 | fits |
| 405 | Take Greta Sorrel - C Polished | ui | find prompt | 14 | 240.0 x 36 | 189.0 | yes | 1 | fits |
| 406 | New card: Greta Sorrel  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 186.4 | yes | 1 | fits |
| 407 | CARD - Greta Sorrel | ui | detail title | 12 | 166 x 27 | 108.8 | yes | 1 | fits |
| 408 | Iron Back | ability_name | card face ability name | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 409 | Iron Back | ability_name | page ability pill | 14 | 146.2 x 22.2 | 57.9 | yes | 1 | fits |
| 410 | Iron Back: the sack sits lighter. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 185.1 | yes | 1 | fits |
| 411 | Ember  -  hauler  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 159.2 | yes | 1 | fits |
| 412 | White, ruddy | heritage | page heritage line | 14 | 219.8 x 14.0 | 73.4 | yes | 1 | fits |
| 413 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 414 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 415 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 416 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 417 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 418 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 419 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 420 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 421 | Pip Wexley | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 75.0 | yes | 1 | fits |
| 422 | Pip Wexley | name | page heading | 16 | 219.8 x 23.8 | 75.0 | yes | 1 | fits |
| 423 | Pip Wexley | name | finder prompt | 14 | 240.0 x 36 | 65.7 | yes | 1 | fits |
| 424 | PIP WEXLEY | name | cinema name (upper) | 23 | 288.0 x 68 | 130.0 | yes | 1 | fits |
| 425 | Take Pip Wexley - C Polished | ui | find prompt | 14 | 240.0 x 36 | 174.2 | yes | 1 | fits |
| 426 | New card: Pip Wexley  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 171.6 | yes | 1 | fits |
| 427 | CARD - Pip Wexley | ui | detail title | 12 | 166 x 27 | 96.1 | yes | 1 | fits |
| 428 | Low Tide | ability_name | card face ability name | 14 | 108.0 x 15 | 56.6 | yes | 1 | fits |
| 429 | Low Tide | ability_name | page ability pill | 14 | 146.2 x 22.2 | 56.6 | yes | 1 | fits |
| 430 | Low Tide: shallow water never slows you. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 244.5 | no | 2 | wraps |
| 431 | Tide  -  scout  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 142.4 | yes | 1 | fits |
| 432 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 433 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 434 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 435 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 436 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 437 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 438 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 439 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 440 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 441 | Anwe Hatch | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 84.1 | yes | 1 | fits |
| 442 | Anwe Hatch | name | page heading | 16 | 219.8 x 23.8 | 84.1 | yes | 1 | fits |
| 443 | Anwe Hatch | name | finder prompt | 14 | 240.0 x 36 | 73.6 | yes | 1 | fits |
| 444 | ANWE HATCH | name | cinema name (upper) | 23 | 288.0 x 68 | 138.0 | yes | 1 | fits |
| 445 | Take Anwe Hatch - C Polished | ui | find prompt | 14 | 240.0 x 36 | 182.2 | yes | 1 | fits |
| 446 | New card: Anwe Hatch  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 179.6 | yes | 1 | fits |
| 447 | CARD - Anwe Hatch | ui | detail title | 12 | 166 x 27 | 102.9 | yes | 1 | fits |
| 448 | Bark Skin | ability_name | card face ability name | 14 | 108.0 x 15 | 59.6 | yes | 1 | fits |
| 449 | Bark Skin | ability_name | page ability pill | 14 | 146.2 x 22.2 | 59.6 | yes | 1 | fits |
| 450 | Bark Skin: thorns do not bite. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 173.0 | yes | 1 | fits |
| 451 | Verdant  -  guard  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 165.0 | yes | 1 | fits |
| 452 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 453 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 454 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 455 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 456 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 457 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 458 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 459 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 460 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 461 | Dora Penry | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 79.6 | yes | 1 | fits |
| 462 | Dora Penry | name | page heading | 16 | 219.8 x 23.8 | 79.6 | yes | 1 | fits |
| 463 | Dora Penry | name | finder prompt | 14 | 240.0 x 36 | 69.6 | yes | 1 | fits |
| 464 | DORA PENRY | name | cinema name (upper) | 23 | 288.0 x 68 | 134.3 | yes | 1 | fits |
| 465 | Take Dora Penry - C Polished | ui | find prompt | 14 | 240.0 x 36 | 178.2 | yes | 1 | fits |
| 466 | New card: Dora Penry  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 175.6 | yes | 1 | fits |
| 467 | CARD - Dora Penry | ui | detail title | 12 | 166 x 27 | 99.5 | yes | 1 | fits |
| 468 | Tall Stack | ability_name | card face ability name | 14 | 108.0 x 15 | 63.4 | yes | 1 | fits |
| 469 | Tall Stack | ability_name | page ability pill | 14 | 146.2 x 22.2 | 63.4 | yes | 1 | fits |
| 470 | Tall Stack: carries a second crate. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 202.8 | yes | 1 | fits |
| 471 | Gale  -  hauler  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 146.1 | yes | 1 | fits |
| 472 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 473 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 474 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 475 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 476 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 477 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 478 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 479 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 480 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 481 | Tove Sandry | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 76.5 | yes | 1 | fits |
| 482 | Tove Sandry | name | page heading | 16 | 219.8 x 23.8 | 87.5 | yes | 1 | fits |
| 483 | Tove Sandry | name | finder prompt | 14 | 240.0 x 36 | 76.5 | yes | 1 | fits |
| 484 | TOVE SANDRY | name | cinema name (upper) | 23 | 288.0 x 68 | 148.5 | yes | 1 | fits |
| 485 | Take Tove Sandry - C Polished | ui | find prompt | 14 | 240.0 x 36 | 185.1 | yes | 1 | fits |
| 486 | New card: Tove Sandry  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 182.5 | yes | 1 | fits |
| 487 | CARD - Tove Sandry | ui | detail title | 12 | 166 x 27 | 105.5 | yes | 1 | fits |
| 488 | Clean Break | ability_name | card face ability name | 14 | 108.0 x 15 | 73.5 | yes | 1 | fits |
| 489 | Clean Break | ability_name | page ability pill | 14 | 146.2 x 22.2 | 73.5 | yes | 1 | fits |
| 490 | Clean Break: seams open on the second swing. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 266.1 | no | 2 | wraps |
| 491 | Radiant  -  cutter  -  Polished | facts | page facts line | 14 | 219.8 x 22.4 | 168.6 | yes | 1 | fits |
| 492 | South Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 69.3 | yes | 1 | fits |
| 493 | LV 3 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 494 | LV 3 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 92.3 | yes | 1 | fits |
| 495 | LV 3 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 99.2 | yes | 1 | fits |
| 496 | LV 3 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.2 | yes | 1 | fits |
| 497 | LV 3 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 103.0 | yes | 1 | fits |
| 498 | LV 3 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 103.0 | yes | 1 | fits |
| 499 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 500 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 501 | Mica Vale | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 67.1 | yes | 1 | fits |
| 502 | Mica Vale | name | page heading | 16 | 219.8 x 23.8 | 67.1 | yes | 1 | fits |
| 503 | Mica Vale | name | finder prompt | 14 | 240.0 x 36 | 58.7 | yes | 1 | fits |
| 504 | MICA VALE | name | cinema name (upper) | 23 | 288.0 x 68 | 115.8 | yes | 1 | fits |
| 505 | Take Mica Vale - D Rough | ui | find prompt | 14 | 240.0 x 36 | 152.7 | yes | 1 | fits |
| 506 | New card: Mica Vale  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 164.7 | yes | 1 | fits |
| 507 | CARD - Mica Vale | ui | detail title | 12 | 166 x 27 | 90.2 | yes | 1 | fits |
| 508 | Steady Hand | ability_name | card face ability name | 14 | 108.0 x 15 | 76.5 | yes | 1 | fits |
| 509 | Steady Hand | ability_name | page ability pill | 14 | 146.2 x 22.2 | 76.5 | yes | 1 | fits |
| 510 | Steady Hand: the first cut of the day is clean. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 269.5 | no | 2 | wraps |
| 511 | Verdant  -  cutter  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 157.7 | yes | 1 | fits |
| 512 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 513 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 514 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 515 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 516 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 517 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 518 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 519 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 520 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 521 | Tavi Flint | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 69.0 | yes | 1 | fits |
| 522 | Tavi Flint | name | page heading | 16 | 219.8 x 23.8 | 69.0 | yes | 1 | fits |
| 523 | Tavi Flint | name | finder prompt | 14 | 240.0 x 36 | 60.3 | yes | 1 | fits |
| 524 | TAVI FLINT | name | cinema name (upper) | 23 | 288.0 x 68 | 118.4 | yes | 1 | fits |
| 525 | Take Tavi Flint - D Rough | ui | find prompt | 14 | 240.0 x 36 | 154.3 | yes | 1 | fits |
| 526 | New card: Tavi Flint  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 166.3 | yes | 1 | fits |
| 527 | CARD - Tavi Flint | ui | detail title | 12 | 166 x 27 | 91.6 | yes | 1 | fits |
| 528 | Flint Spark | ability_name | card face ability name | 14 | 108.0 x 15 | 70.4 | yes | 1 | fits |
| 529 | Flint Spark | ability_name | page ability pill | 14 | 146.2 x 22.2 | 70.4 | yes | 1 | fits |
| 530 | Flint Spark: a spark shows the next seam. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 246.5 | no | 2 | wraps |
| 531 | Ember  -  cutter  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 148.4 | yes | 1 | fits |
| 532 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 533 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 534 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 535 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 536 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 537 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 538 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 539 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 540 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 541 | Hild Fenwick | name | card face name (auto 14 px) | 14 | 84.0 x 32.0 | 78.2 | yes | 1 | fits |
| 542 | Hild Fenwick | name | page heading | 16 | 219.8 x 23.8 | 89.3 | yes | 1 | fits |
| 543 | Hild Fenwick | name | finder prompt | 14 | 240.0 x 36 | 78.2 | yes | 1 | fits |
| 544 | HILD FENWICK | name | cinema name (upper) | 23 | 288.0 x 68 | 150.5 | yes | 1 | fits |
| 545 | Take Hild Fenwick - D Rough | ui | find prompt | 14 | 240.0 x 36 | 172.1 | yes | 1 | fits |
| 546 | New card: Hild Fenwick  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 184.1 | yes | 1 | fits |
| 547 | CARD - Hild Fenwick | ui | detail title | 12 | 166 x 27 | 106.8 | yes | 1 | fits |
| 548 | Sure Grip | ability_name | card face ability name | 14 | 108.0 x 15 | 59.6 | yes | 1 | fits |
| 549 | Sure Grip | ability_name | page ability pill | 14 | 146.2 x 22.2 | 59.6 | yes | 1 | fits |
| 550 | Sure Grip: picks do not slip. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 160.6 | yes | 1 | fits |
| 551 | Ember  -  hauler  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 145.5 | yes | 1 | fits |
| 552 | White, ruddy | heritage | page heritage line | 14 | 219.8 x 14.0 | 73.4 | yes | 1 | fits |
| 553 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 554 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 555 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 556 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 557 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 558 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 559 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 560 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 561 | Mara Copp | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 74.2 | yes | 1 | fits |
| 562 | Mara Copp | name | page heading | 16 | 219.8 x 23.8 | 74.2 | yes | 1 | fits |
| 563 | Mara Copp | name | finder prompt | 14 | 240.0 x 36 | 64.9 | yes | 1 | fits |
| 564 | MARA COPP | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 565 | Take Mara Copp - D Rough | ui | find prompt | 14 | 240.0 x 36 | 158.9 | yes | 1 | fits |
| 566 | New card: Mara Copp  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 170.9 | yes | 1 | fits |
| 567 | CARD - Mara Copp | ui | detail title | 12 | 166 x 27 | 95.5 | yes | 1 | fits |
| 568 | Wet Stone | ability_name | card face ability name | 14 | 108.0 x 15 | 64.9 | yes | 1 | fits |
| 569 | Wet Stone | ability_name | page ability pill | 14 | 146.2 x 22.2 | 64.9 | yes | 1 | fits |
| 570 | Wet Stone: cuts in the wet still land. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 216.5 | yes | 1 | fits |
| 571 | Tide  -  cutter  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 135.2 | yes | 1 | fits |
| 572 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 573 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 574 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 575 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 576 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 577 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 578 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 579 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 580 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 581 | Nan Sill | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 53.1 | yes | 1 | fits |
| 582 | Nan Sill | name | page heading | 16 | 219.8 x 23.8 | 53.1 | yes | 1 | fits |
| 583 | Nan Sill | name | finder prompt | 14 | 240.0 x 36 | 46.5 | yes | 1 | fits |
| 584 | NAN SILL | name | cinema name (upper) | 23 | 288.0 x 68 | 97.9 | yes | 1 | fits |
| 585 | Take Nan Sill - D Rough | ui | find prompt | 14 | 240.0 x 36 | 140.5 | yes | 1 | fits |
| 586 | New card: Nan Sill  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 152.5 | yes | 1 | fits |
| 587 | CARD - Nan Sill | ui | detail title | 12 | 166 x 27 | 79.7 | yes | 1 | fits |
| 588 | Moss Pack | ability_name | card face ability name | 14 | 108.0 x 15 | 64.9 | yes | 1 | fits |
| 589 | Moss Pack | ability_name | page ability pill | 14 | 146.2 x 22.2 | 64.9 | yes | 1 | fits |
| 590 | Moss Pack: the sack never snags. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 194.0 | yes | 1 | fits |
| 591 | Verdant  -  hauler  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 154.8 | yes | 1 | fits |
| 592 | South Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 69.3 | yes | 1 | fits |
| 593 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 594 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 595 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 596 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 597 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 598 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 599 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 600 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 601 | Tobit Rye | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 68.1 | yes | 1 | fits |
| 602 | Tobit Rye | name | page heading | 16 | 219.8 x 23.8 | 68.1 | yes | 1 | fits |
| 603 | Tobit Rye | name | finder prompt | 14 | 240.0 x 36 | 59.6 | yes | 1 | fits |
| 604 | TOBIT RYE | name | cinema name (upper) | 23 | 288.0 x 68 | 112.1 | yes | 1 | fits |
| 605 | Take Tobit Rye - D Rough | ui | find prompt | 14 | 240.0 x 36 | 153.6 | yes | 1 | fits |
| 606 | New card: Tobit Rye  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 165.6 | yes | 1 | fits |
| 607 | CARD - Tobit Rye | ui | detail title | 12 | 166 x 27 | 90.9 | yes | 1 | fits |
| 608 | Watch | ability_name | card face ability name | 14 | 108.0 x 15 | 38.6 | yes | 1 | fits |
| 609 | Watch | ability_name | page ability pill | 14 | 146.2 x 22.2 | 38.6 | yes | 1 | fits |
| 610 | Watch: you see a fight coming. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 177.2 | yes | 1 | fits |
| 611 | Gale  -  guard  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 128.7 | yes | 1 | fits |
| 612 | Middle Eastern | heritage | page heritage line | 14 | 219.8 x 14.0 | 88.1 | yes | 1 | fits |
| 613 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 614 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 615 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 616 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 617 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 618 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 619 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 620 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 621 | Elska Dimm | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 81.5 | yes | 1 | fits |
| 622 | Elska Dimm | name | page heading | 16 | 219.8 x 23.8 | 81.5 | yes | 1 | fits |
| 623 | Elska Dimm | name | finder prompt | 14 | 240.0 x 36 | 71.4 | yes | 1 | fits |
| 624 | ELSKA DIMM | name | cinema name (upper) | 23 | 288.0 x 68 | 133.7 | yes | 1 | fits |
| 625 | Take Elska Dimm - D Rough | ui | find prompt | 14 | 240.0 x 36 | 165.3 | yes | 1 | fits |
| 626 | New card: Elska Dimm  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 177.3 | yes | 1 | fits |
| 627 | CARD - Elska Dimm | ui | detail title | 12 | 166 x 27 | 101.0 | yes | 1 | fits |
| 628 | Dark Eyes | ability_name | card face ability name | 14 | 108.0 x 15 | 62.7 | yes | 1 | fits |
| 629 | Dark Eyes | ability_name | page ability pill | 14 | 146.2 x 22.2 | 62.7 | yes | 1 | fits |
| 630 | Dark Eyes: you carry on in the dark. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 209.3 | yes | 1 | fits |
| 631 | Umbra  -  hauler  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 145.5 | yes | 1 | fits |
| 632 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 633 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 634 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 635 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 636 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 637 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 638 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 639 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 640 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 641 | Wren Stub | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 74.2 | yes | 1 | fits |
| 642 | Wren Stub | name | page heading | 16 | 219.8 x 23.8 | 74.2 | yes | 1 | fits |
| 643 | Wren Stub | name | finder prompt | 14 | 240.0 x 36 | 64.9 | yes | 1 | fits |
| 644 | WREN STUB | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 645 | Take Wren Stub - D Rough | ui | find prompt | 14 | 240.0 x 36 | 158.9 | yes | 1 | fits |
| 646 | New card: Wren Stub  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 170.9 | yes | 1 | fits |
| 647 | CARD - Wren Stub | ui | detail title | 12 | 166 x 27 | 95.5 | yes | 1 | fits |
| 648 | Small Light | ability_name | card face ability name | 14 | 108.0 x 15 | 71.2 | yes | 1 | fits |
| 649 | Small Light | ability_name | page ability pill | 14 | 146.2 x 22.2 | 71.2 | yes | 1 | fits |
| 650 | Small Light: a stub lamp that never dies. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 237.8 | no | 2 | wraps |
| 651 | Radiant  -  scout  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 148.3 | yes | 1 | fits |
| 652 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 653 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 654 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 655 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 656 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 657 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 658 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 659 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 660 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 661 | Kit Tolley | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 69.0 | yes | 1 | fits |
| 662 | Kit Tolley | name | page heading | 16 | 219.8 x 23.8 | 69.0 | yes | 1 | fits |
| 663 | Kit Tolley | name | finder prompt | 14 | 240.0 x 36 | 60.3 | yes | 1 | fits |
| 664 | KIT TOLLEY | name | cinema name (upper) | 23 | 288.0 x 68 | 126.4 | yes | 1 | fits |
| 665 | Take Kit Tolley - D Rough | ui | find prompt | 14 | 240.0 x 36 | 154.3 | yes | 1 | fits |
| 666 | New card: Kit Tolley  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 166.3 | yes | 1 | fits |
| 667 | CARD - Kit Tolley | ui | detail title | 12 | 166 x 27 | 91.6 | yes | 1 | fits |
| 668 | Cinder Trail | ability_name | card face ability name | 14 | 108.0 x 15 | 74.2 | yes | 1 | fits |
| 669 | Cinder Trail | ability_name | page ability pill | 14 | 146.2 x 22.2 | 74.2 | yes | 1 | fits |
| 670 | Cinder Trail: marks the way back. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 197.2 | yes | 1 | fits |
| 671 | Ember  -  scout  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 141.9 | yes | 1 | fits |
| 672 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 673 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 674 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 675 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 676 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 677 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 678 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 679 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 680 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 681 | Sook Fern | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 71.7 | yes | 1 | fits |
| 682 | Sook Fern | name | page heading | 16 | 219.8 x 23.8 | 71.7 | yes | 1 | fits |
| 683 | Sook Fern | name | finder prompt | 14 | 240.0 x 36 | 62.7 | yes | 1 | fits |
| 684 | SOOK FERN | name | cinema name (upper) | 23 | 288.0 x 68 | 120.1 | yes | 1 | fits |
| 685 | Take Sook Fern - D Rough | ui | find prompt | 14 | 240.0 x 36 | 156.7 | yes | 1 | fits |
| 686 | New card: Sook Fern  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 168.7 | yes | 1 | fits |
| 687 | CARD - Sook Fern | ui | detail title | 12 | 166 x 27 | 93.6 | yes | 1 | fits |
| 688 | Cool Cloth | ability_name | card face ability name | 14 | 108.0 x 15 | 63.4 | yes | 1 | fits |
| 689 | Cool Cloth | ability_name | page ability pill | 14 | 146.2 x 22.2 | 63.4 | yes | 1 | fits |
| 690 | Cool Cloth: stops a small bleed. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 181.1 | yes | 1 | fits |
| 691 | Tide  -  healer  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 132.3 | yes | 1 | fits |
| 692 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 693 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 694 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 695 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 696 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 697 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 698 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 699 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 700 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 701 | Bree Odam | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 76.2 | yes | 1 | fits |
| 702 | Bree Odam | name | page heading | 16 | 219.8 x 23.8 | 76.2 | yes | 1 | fits |
| 703 | Bree Odam | name | finder prompt | 14 | 240.0 x 36 | 66.7 | yes | 1 | fits |
| 704 | BREE ODAM | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 705 | Take Bree Odam - D Rough | ui | find prompt | 14 | 240.0 x 36 | 160.6 | yes | 1 | fits |
| 706 | New card: Bree Odam  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 172.6 | yes | 1 | fits |
| 707 | CARD - Bree Odam | ui | detail title | 12 | 166 x 27 | 97.0 | yes | 1 | fits |
| 708 | Hedge Path | ability_name | card face ability name | 14 | 108.0 x 15 | 69.6 | yes | 1 | fits |
| 709 | Hedge Path | ability_name | page ability pill | 14 | 146.2 x 22.2 | 69.6 | yes | 1 | fits |
| 710 | Hedge Path: finds the short way. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 192.7 | yes | 1 | fits |
| 711 | Verdant  -  scout  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 151.2 | yes | 1 | fits |
| 712 | Mixed, Black and White | heritage | page heritage line | 14 | 219.8 x 14.0 | 132.4 | yes | 1 | fits |
| 713 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 714 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 715 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 716 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 717 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 718 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 719 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 720 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 721 | Coby Hobb | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 71.7 | yes | 1 | fits |
| 722 | Coby Hobb | name | page heading | 16 | 219.8 x 23.8 | 71.7 | yes | 1 | fits |
| 723 | Coby Hobb | name | finder prompt | 14 | 240.0 x 36 | 62.7 | yes | 1 | fits |
| 724 | COBY HOBB | name | cinema name (upper) | 23 | 288.0 x 68 | 120.1 | yes | 1 | fits |
| 725 | Take Coby Hobb - D Rough | ui | find prompt | 14 | 240.0 x 36 | 156.7 | yes | 1 | fits |
| 726 | New card: Coby Hobb  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 168.7 | yes | 1 | fits |
| 727 | CARD - Coby Hobb | ui | detail title | 12 | 166 x 27 | 93.6 | yes | 1 | fits |
| 728 | Even Load | ability_name | card face ability name | 14 | 108.0 x 15 | 62.7 | yes | 1 | fits |
| 729 | Even Load | ability_name | page ability pill | 14 | 146.2 x 22.2 | 62.7 | yes | 1 | fits |
| 730 | Even Load: two sacks, one trip. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 183.3 | yes | 1 | fits |
| 731 | Gale  -  hauler  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 132.3 | yes | 1 | fits |
| 732 | Black | heritage | page heritage line | 14 | 219.8 x 14.0 | 31.4 | yes | 1 | fits |
| 733 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 734 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 735 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 736 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 737 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 738 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 739 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 740 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 741 | Lyn Sallow | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 77.0 | yes | 1 | fits |
| 742 | Lyn Sallow | name | page heading | 16 | 219.8 x 23.8 | 77.0 | yes | 1 | fits |
| 743 | Lyn Sallow | name | finder prompt | 14 | 240.0 x 36 | 67.4 | yes | 1 | fits |
| 744 | LYN SALLOW | name | cinema name (upper) | 23 | 288.0 x 68 | 138.0 | yes | 1 | fits |
| 745 | Take Lyn Sallow - D Rough | ui | find prompt | 14 | 240.0 x 36 | 161.4 | yes | 1 | fits |
| 746 | New card: Lyn Sallow  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 173.4 | yes | 1 | fits |
| 747 | CARD - Lyn Sallow | ui | detail title | 12 | 166 x 27 | 97.6 | yes | 1 | fits |
| 748 | Low Guard | ability_name | card face ability name | 14 | 108.0 x 15 | 66.7 | yes | 1 | fits |
| 749 | Low Guard | ability_name | page ability pill | 14 | 146.2 x 22.2 | 66.7 | yes | 1 | fits |
| 750 | Low Guard: takes a bump. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 150.0 | yes | 1 | fits |
| 751 | Umbra  -  guard  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 141.9 | yes | 1 | fits |
| 752 | East Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 62.8 | yes | 1 | fits |
| 753 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 754 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 755 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 756 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 757 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 758 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 759 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 760 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 761 | Peg Doss | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 63.7 | yes | 1 | fits |
| 762 | Peg Doss | name | page heading | 16 | 219.8 x 23.8 | 63.7 | yes | 1 | fits |
| 763 | Peg Doss | name | finder prompt | 14 | 240.0 x 36 | 55.8 | yes | 1 | fits |
| 764 | PEG DOSS | name | cinema name (upper) | 23 | 288.0 x 68 | 105.8 | yes | 1 | fits |
| 765 | Take Peg Doss - D Rough | ui | find prompt | 14 | 240.0 x 36 | 149.8 | yes | 1 | fits |
| 766 | New card: Peg Doss  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 161.8 | yes | 1 | fits |
| 767 | CARD - Peg Doss | ui | detail title | 12 | 166 x 27 | 87.7 | yes | 1 | fits |
| 768 | Bright Load | ability_name | card face ability name | 14 | 108.0 x 15 | 73.5 | yes | 1 | fits |
| 769 | Bright Load | ability_name | page ability pill | 14 | 146.2 x 22.2 | 73.5 | yes | 1 | fits |
| 770 | Bright Load: ore glints in the sack. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 203.5 | yes | 1 | fits |
| 771 | Radiant  -  hauler  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 151.9 | yes | 1 | fits |
| 772 | Latina | heritage | page heritage line | 14 | 219.8 x 14.0 | 37.9 | yes | 1 | fits |
| 773 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 774 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 775 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 776 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 777 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 778 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 779 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 780 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 781 | Letty Brim | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 80.6 | yes | 1 | fits |
| 782 | Letty Brim | name | page heading | 16 | 219.8 x 23.8 | 80.6 | yes | 1 | fits |
| 783 | Letty Brim | name | finder prompt | 14 | 240.0 x 36 | 70.5 | yes | 1 | fits |
| 784 | LETTY BRIM | name | cinema name (upper) | 23 | 288.0 x 68 | 130.0 | yes | 1 | fits |
| 785 | Take Letty Brim - D Rough | ui | find prompt | 14 | 240.0 x 36 | 164.5 | yes | 1 | fits |
| 786 | New card: Letty Brim  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 176.5 | yes | 1 | fits |
| 787 | CARD - Letty Brim | ui | detail title | 12 | 166 x 27 | 100.3 | yes | 1 | fits |
| 788 | Hearth Guard | ability_name | card face ability name | 14 | 108.0 x 15 | 83.5 | yes | 1 | fits |
| 789 | Hearth Guard | ability_name | page ability pill | 14 | 146.2 x 22.2 | 83.5 | yes | 1 | fits |
| 790 | Hearth Guard: stands near the fire. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 208.6 | yes | 1 | fits |
| 791 | Ember  -  guard  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 141.9 | yes | 1 | fits |
| 792 | Middle Eastern | heritage | page heritage line | 14 | 219.8 x 14.0 | 88.1 | yes | 1 | fits |
| 793 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 794 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 795 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 796 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 797 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 798 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 799 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 800 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 801 | Ria Tull | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 53.1 | yes | 1 | fits |
| 802 | Ria Tull | name | page heading | 16 | 219.8 x 23.8 | 53.1 | yes | 1 | fits |
| 803 | Ria Tull | name | finder prompt | 14 | 240.0 x 36 | 46.5 | yes | 1 | fits |
| 804 | RIA TULL | name | cinema name (upper) | 23 | 288.0 x 68 | 97.9 | yes | 1 | fits |
| 805 | Take Ria Tull - D Rough | ui | find prompt | 14 | 240.0 x 36 | 140.5 | yes | 1 | fits |
| 806 | New card: Ria Tull  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 152.5 | yes | 1 | fits |
| 807 | CARD - Ria Tull | ui | detail title | 12 | 166 x 27 | 79.7 | yes | 1 | fits |
| 808 | Wave Step | ability_name | card face ability name | 14 | 108.0 x 15 | 64.9 | yes | 1 | fits |
| 809 | Wave Step | ability_name | page ability pill | 14 | 146.2 x 22.2 | 64.9 | yes | 1 | fits |
| 810 | Wave Step: never slips on wet rock. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 208.6 | yes | 1 | fits |
| 811 | Tide  -  guard  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 128.7 | yes | 1 | fits |
| 812 | South Asian | heritage | page heritage line | 14 | 219.8 x 14.0 | 69.3 | yes | 1 | fits |
| 813 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 814 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 815 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 816 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 817 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 818 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 819 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 820 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 821 | June Moss | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 74.2 | yes | 1 | fits |
| 822 | June Moss | name | page heading | 16 | 219.8 x 23.8 | 74.2 | yes | 1 | fits |
| 823 | June Moss | name | finder prompt | 14 | 240.0 x 36 | 64.9 | yes | 1 | fits |
| 824 | JUNE MOSS | name | cinema name (upper) | 23 | 288.0 x 68 | 123.7 | yes | 1 | fits |
| 825 | Take June Moss - D Rough | ui | find prompt | 14 | 240.0 x 36 | 158.9 | yes | 1 | fits |
| 826 | New card: June Moss  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 170.9 | yes | 1 | fits |
| 827 | CARD - June Moss | ui | detail title | 12 | 166 x 27 | 95.5 | yes | 1 | fits |
| 828 | Root Cut | ability_name | card face ability name | 14 | 108.0 x 15 | 55.8 | yes | 1 | fits |
| 829 | Root Cut | ability_name | page ability pill | 14 | 146.2 x 22.2 | 55.8 | yes | 1 | fits |
| 830 | Root Cut: seams under roots open. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 202.2 | yes | 1 | fits |
| 831 | Verdant  -  cutter  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 157.7 | yes | 1 | fits |
| 832 | Mixed, Black and White | heritage | page heritage line | 14 | 219.8 x 14.0 | 132.4 | yes | 1 | fits |
| 833 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 834 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 835 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 836 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 837 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 838 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 839 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 840 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 841 | Ede Prowse | name | card face name (auto 16 px) | 16 | 84.0 x 32.0 | 84.1 | yes | 1 | fits |
| 842 | Ede Prowse | name | page heading | 16 | 219.8 x 23.8 | 84.1 | yes | 1 | fits |
| 843 | Ede Prowse | name | finder prompt | 14 | 240.0 x 36 | 73.6 | yes | 1 | fits |
| 844 | EDE PROWSE | name | cinema name (upper) | 23 | 288.0 x 68 | 138.0 | yes | 1 | fits |
| 845 | Take Ede Prowse - D Rough | ui | find prompt | 14 | 240.0 x 36 | 167.6 | yes | 1 | fits |
| 846 | New card: Ede Prowse  -  tap | ui | reveal chip | 14 | 220.0 x 34 | 179.6 | yes | 1 | fits |
| 847 | CARD - Ede Prowse | ui | detail title | 12 | 166 x 27 | 102.9 | yes | 1 | fits |
| 848 | Thin Edge | ability_name | card face ability name | 14 | 108.0 x 15 | 59.6 | yes | 1 | fits |
| 849 | Thin Edge | ability_name | page ability pill | 14 | 146.2 x 22.2 | 59.6 | yes | 1 | fits |
| 850 | Thin Edge: cuts small seams fast. | ability_sentence | page ability sentence (wrapped box) | 14 | 219.8 x 95.2 | 197.2 | yes | 1 | fits |
| 851 | Gale  -  cutter  -  Rough | facts | page facts line | 14 | 219.8 x 22.4 | 135.2 | yes | 1 | fits |
| 852 | White, pale | heritage | page heritage line | 14 | 219.8 x 14.0 | 63.9 | yes | 1 | fits |
| 853 | LV 1 - BOND 0% | stat | page bond line | 14 | 219.8 x 14.3 | 89.2 | yes | 1 | fits |
| 854 | LV 1 - BOND 0% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 89.2 | yes | 1 | fits |
| 855 | LV 1 - BOND 50% | stat | page bond line | 14 | 219.8 x 14.3 | 96.1 | yes | 1 | fits |
| 856 | LV 1 - BOND 50% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 96.1 | yes | 1 | fits |
| 857 | LV 1 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 99.9 | yes | 1 | fits |
| 858 | LV 1 - BOND 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 99.9 | yes | 1 | fits |
| 859 | LV 999 - BOND 100% | stat | page bond line | 14 | 219.8 x 14.3 | 116.9 | yes | 1 | fits |
| 860 | L999 100% | stat | card face stat (selected by statText) | 14 | 108.0 x 15 | 57.9 | yes | 1 | fits |
| 861 | PRISM | rarity | card face rarity (upper) | 14 | 84.0 x 15 | 38.4 | yes | 1 | fits |
| 862 | Prism | rarity | page facts rarity | 14 | 219.8 x 22.4 | 35.1 | yes | 1 | fits |
| 863 | PRISM 2 | rarity | tier filter button | 11 | 84.0 x 44 | 38.1 | yes | 1 | fits |
| 864 | PRISM   2 / 2 | rarity | tier section header | 12 | 268 x 18 | 69.1 | yes | 1 | fits |
| 865 | RADIANT | rarity | card face rarity (upper) | 14 | 84.0 x 15 | 52.6 | yes | 1 | fits |
| 866 | Radiant | rarity | page facts rarity | 14 | 219.8 x 22.4 | 44.4 | yes | 1 | fits |
| 867 | RADIANT 4 | rarity | tier filter button | 11 | 84.0 x 44 | 49.3 | yes | 1 | fits |
| 868 | RADIANT   4 / 4 | rarity | tier section header | 12 | 268 x 18 | 82.0 | yes | 1 | fits |
| 869 | LUSTROUS | rarity | card face rarity (upper) | 14 | 84.0 x 15 | 65.3 | yes | 1 | fits |
| 870 | Lustrous | rarity | page facts rarity | 14 | 219.8 x 22.4 | 53.9 | yes | 1 | fits |
| 871 | LUSTROUS 7 | rarity | tier filter button | 11 | 84.0 x 44 | 59.3 | yes | 1 | fits |
| 872 | LUSTROUS   7 / 7 | rarity | tier section header | 12 | 268 x 18 | 93.6 | yes | 1 | fits |
| 873 | POLISHED | rarity | card face rarity (upper) | 14 | 84.0 x 15 | 60.8 | yes | 1 | fits |
| 874 | Polished | rarity | page facts rarity | 14 | 219.8 x 22.4 | 48.1 | yes | 1 | fits |
| 875 | POLISHED 12 | rarity | tier filter button | 11 | 84.0 x 44 | 58.6 | yes | 1 | fits |
| 876 | POLISHED   12 / 12 | rarity | tier section header | 12 | 268 x 18 | 96.0 | yes | 1 | fits |
| 877 | ROUGH | rarity | card face rarity (upper) | 14 | 84.0 x 15 | 40.8 | yes | 1 | fits |
| 878 | Rough | rarity | page facts rarity | 14 | 219.8 x 22.4 | 34.3 | yes | 1 | fits |
| 879 | ROUGH 18 | rarity | tier filter button | 11 | 84.0 x 44 | 42.9 | yes | 1 | fits |
| 880 | ROUGH   18 / 18 | rarity | tier section header | 12 | 268 x 18 | 77.9 | yes | 1 | fits |
| 881 | ALL 43 | rarity | tier filter button | 11 | 84.0 x 44 | 34.3 | yes | 1 | fits |
| 882 | EMBER 8 | family | family filter button | 12 | 84.0 x 44 | 45.5 | yes | 1 | fits |
| 883 | Ember | family | page facts family | 14 | 219.8 x 22.4 | 38.0 | yes | 1 | fits |
| 884 | TIDE 8 | family | family filter button | 12 | 84.0 x 44 | 32.8 | yes | 1 | fits |
| 885 | Tide | family | page facts family | 14 | 219.8 x 22.4 | 24.8 | yes | 1 | fits |
| 886 | VERDANT 8 | family | family filter button | 12 | 84.0 x 44 | 57.7 | yes | 1 | fits |
| 887 | Verdant | family | page facts family | 14 | 219.8 x 22.4 | 47.4 | yes | 1 | fits |
| 888 | GALE 7 | family | family filter button | 12 | 84.0 x 44 | 36.7 | yes | 1 | fits |
| 889 | Gale | family | page facts family | 14 | 219.8 x 22.4 | 24.8 | yes | 1 | fits |
| 890 | UMBRA 5 | family | family filter button | 12 | 84.0 x 44 | 45.5 | yes | 1 | fits |
| 891 | Umbra | family | page facts family | 14 | 219.8 x 22.4 | 38.0 | yes | 1 | fits |
| 892 | RADIANT 7 | family | family filter button | 12 | 84.0 x 44 | 53.8 | yes | 1 | fits |
| 893 | Radiant | family | page facts family | 14 | 219.8 x 22.4 | 44.4 | yes | 1 | fits |
| 894 | ALL 43 | family | family filter button | 12 | 84.0 x 44 | 37.4 | yes | 1 | fits |
| 895 | Wellmouth street | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 103.2 | yes | 1 | fits |
| 896 | Wellmouth plaza | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 93.8 | yes | 1 | fits |
| 897 | Cutting House bench | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 118.6 | yes | 1 | fits |
| 898 | Mine mouth | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 67.0 | yes | 1 | fits |
| 899 | Bottom of the mine | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 115.0 | yes | 1 | fits |
| 900 | Great Tree route | zone | card face locked where (also page locked) | 14 | 132.0 x 18 | 102.0 | yes | 1 | fits |
| 901 | YOUR CARDS | ui | binder page title | 16 | 196.0 x 20 | 93.4 | yes | 1 | fits |
| 902 | tap a card to flip | ui | binder page hint | 12 | 188.0 x 16 | 85.8 | yes | 1 | fits |
| 903 | 0 / 43 met | ui | binder count label | 12 | 100.0 x 16 | 54.8 | yes | 1 | fits |
| 904 | 43 / 43 met | ui | binder count label | 12 | 100.0 x 16 | 60.7 | yes | 1 | fits |
| 905 | CARD | ui | detail title | 12 | 166 x 27 | 29.7 | yes | 1 | fits |
| 906 | CARD - NOT MET | ui | locked detail title | 12 | 166 x 27 | 89.6 | yes | 1 | fits |
| 907 | her card is yours  -  tap to skip | ui | reveal cinema line | 14 | 288.0 x 20 | 180.9 | yes | 1 | fits |
| 908 | New card | ui | reveal chip initial | 14 | 220.0 x 34 | 58.0 | yes | 1 | fits |
| 909 | New card: ?  -  tap | ui | reveal chip fallback | 14 | 220.0 x 34 | 112.9 | yes | 1 | fits |
| 910 | Party | ui | party edge title | 12 | 84 x 18 | 31.2 | yes | 1 | fits |
| 911 | CLOSE | ui | shared close button | 12 | 100 x 26 | 37.1 | yes | 1 | fits |
| 912 | NOT MET | locked | locked card face tag | 14 | 132.0 x 18 | 58.0 | yes | 1 | fits |
| 913 | NOT MET | locked | locked page heading | 16 | 219.8 x 23.8 | 66.3 | yes | 1 | fits |
| 914 | LOCKED | locked | locked page pill | 14 | 146.2 x 22.2 | 51.9 | yes | 1 | fits |
| 915 | HIDDEN | locked | locked page facts | 14 | 219.8 x 22.4 | 44.4 | yes | 1 | fits |
| 916 | ? ? ? | locked | locked card face name and ability | 13 | 84.0 x 32 | 26.4 | yes | 1 | fits |
| 917 | LV ? - BOND ?% | locked | locked page bond line | 14 | 219.8 x 14.3 | 92.3 | yes | 1 | fits |
| 918 | ? | locked | locked rarity, rank and page rank | 14 | 84.0 x 15 | 6.9 | yes | 1 | fits |
| 919 | Unknown girl | label | missing page name fallback | 16 | 219.8 x 23.8 | 90.9 | yes | 1 | fits |
| 920 | No ability recorded. | label | missing ability sentence fallback | 14 | 219.8 x 95.2 | 114.8 | yes | 1 | fits |
| 921 | Ability | label | missing ability face name fallback | 14 | 108.0 x 15 | 40.9 | yes | 1 | fits |
| 922 | Ability | label | missing ability page pill fallback | 14 | 146.2 x 22.2 | 40.9 | yes | 1 | fits |

## 43 look sentences

The 43 look sentences come from the real Roster look data, read from code, not from a doc. The 43 look sentences are not drawn on the phone; they are shown in the art contract for the artist. No two girls share a sentence and all 43 match Roster look data.

| Girl | Look sentence | Drawn on phone |
|---|---|---|
| sable | Sable Vane is a pale-skinned light-bearer with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Prism card. | no |
| orla | Orla Quill is a warm-skinned healer with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Prism card. | no |
| ines | Ines Marrow is a warm-skinned cutter with red hair tied back, wearing rust cloth with Ember trim, shown as a calm portrait for her Radiant card. | no |
| brannoc | Brannoc Wisp is a pale-skinned scout with ash hair in a bob, wearing grey cloth with Gale trim, shown as a calm portrait for her Radiant card. | no |
| ysolde | Ysolde Fen is a warm-skinned healer with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Radiant card. | no |
| corin | Corin Slate is a warm-skinned guard with short dark hair, wearing slate cloth with Tide trim, shown as a calm portrait for her Radiant card. | no |
| wrenna | Wrenna Pike is a pale-skinned scout with fair hair tied back, wearing sea cloth with Tide trim, shown as a calm portrait for her Lustrous card. | no |
| cass | Cass Loom is a warm-skinned hauler with red hair in a bob, wearing rust cloth with Ember trim, shown as a calm portrait for her Lustrous card. | no |
| nell | Nell Farrow is a warm-skinned cutter with brown hair in a braid, wearing moss cloth with Verdant trim, shown as a calm portrait for her Lustrous card. | no |
| ode | Ode Ashby is a pale-skinned scout with short ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Lustrous card. | no |
| tamsin | Tamsin Vell is a warm-skinned guard with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Lustrous card. | no |
| rook | Rook Halloway is a pale-skinned light-bearer with short silver hair, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Lustrous card. | no |
| mira | Mira Sedge is a warm-skinned healer with fair hair in a bob, wearing sea cloth with Tide trim, shown as a calm portrait for her Lustrous card. | no |
| pippa | Pippa Posy is a warm-skinned guard with gold hair in a bob, wearing gold cloth with Radiant trim, shown as a calm portrait for her Polished card. | no |
| bess | Bess Crag is a warm-skinned cutter with red hair tied back, wearing rust cloth with Ember trim, shown as a calm portrait for her Polished card. | no |
| ivo | Ivo Penn is a warm-skinned guard with short dark hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Polished card. | no |
| lune | Lune Mock is a pale-skinned hauler with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Polished card. | no |
| sera | Sera Thistle is a pale-skinned scout with ash hair in a braid, wearing grey cloth with Gale trim, shown as a calm portrait for her Polished card. | no |
| odile | Odile Nett is a warm-skinned cutter with black hair tied back, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Polished card. | no |
| fen | Fen Marlowe is a warm-skinned healer with silver hair in a bob, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Polished card. | no |
| greta | Greta Sorrel is a pale-skinned hauler with red hair in a bob, wearing rust cloth with Ember trim, shown as a calm portrait for her Polished card. | no |
| pip | Pip Wexley is a warm-skinned scout with short fair hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Polished card. | no |
| anwe | Anwe Hatch is a warm-skinned guard with brown hair tied back, wearing moss cloth with Verdant trim, shown as a calm portrait for her Polished card. | no |
| dora | Dora Penry is a warm-skinned hauler with long ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Polished card. | no |
| tove | Tove Sandry is a pale-skinned cutter with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Polished card. | no |
| mica | Mica Vale is a warm-skinned cutter with brown hair in a bob, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. | no |
| tavi | Tavi Flint is a warm-skinned cutter with short black hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. | no |
| hild | Hild Fenwick is a pale-skinned hauler with red hair in a braid, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. | no |
| mara | Mara Copp is a warm-skinned cutter with fair hair in a bob, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. | no |
| nan | Nan Sill is a pale-skinned hauler with short brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. | no |
| tobit | Tobit Rye is a warm-skinned guard with short ash hair, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. | no |
| elska | Elska Dimm is a pale-skinned hauler with long black hair, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Rough card. | no |
| wren | Wren Stub is a warm-skinned scout with silver hair in a bob, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Rough card. | no |
| kit | Kit Tolley is a warm-skinned scout with short red hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. | no |
| sook | Sook Fern is a pale-skinned healer with long fair hair, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. | no |
| bree | Bree Odam is a warm-skinned scout with brown hair tied back, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. | no |
| coby | Coby Hobb is a pale-skinned hauler with ash hair in a bob, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. | no |
| lyn | Lyn Sallow is a warm-skinned guard with black hair in a bob, wearing charcoal cloth with Umbra trim, shown as a calm portrait for her Rough card. | no |
| peg | Peg Doss is a pale-skinned hauler with silver hair in a braid, wearing ivory cloth with Radiant trim, shown as a calm portrait for her Rough card. | no |
| letty | Letty Brim is a warm-skinned guard with long red hair, wearing rust cloth with Ember trim, shown as a calm portrait for her Rough card. | no |
| ria | Ria Tull is a warm-skinned guard with fair hair in a braid, wearing sea cloth with Tide trim, shown as a calm portrait for her Rough card. | no |
| june | June Moss is a warm-skinned cutter with long brown hair, wearing moss cloth with Verdant trim, shown as a calm portrait for her Rough card. | no |
| ede | Ede Prowse is a pale-skinned cutter with ash hair tied back, wearing grey cloth with Gale trim, shown as a calm portrait for her Rough card. | no |

## Fixes done in lane

| # | Fault fixed | File changed | Test |
|---:|---|---|---|
| 1 | Empty or whitespace ability no longer gives a blank page pill or face ability; both show Ability, sentence shows No ability recorded. | CardArt.luau (beta and map copy) | `test_card_pass79_round06.py` |
| 2 | FindTruth world label falls back to ? when rarity is nil or empty, so it never prints a trailing space. | FindTruth.luau (beta and map copy) | `test_card_pass79_round07.py` |
| 3 | Zone labels mine mouth and bottom of the mine start with a capital letter: Mine mouth and Bottom of the mine. | Roster.luau (beta and map copy); old pass 52 and 53 expected maps updated | `test_card_pass79_round08.py` |
| 4 | Heritage labels Mixed, Black and white become Mixed, Black and White in the five mixed rows. | Roster.luau (beta and map copy) | `test_card_pass79_round09.py` |
| 5 | Status line Cards already started now ends with a full stop like the other Cards status lines. | GirlCards.luau (beta and map copy) | `test_card_pass79_round10.py` |

## Taste calls for Arslan

| Topic | What is there today | One line recommendation |
|---|---|---|
| Rarity case | Card face rarity is uppercase (PRISM, LUSTROUS) and the page facts line is title case (Prism, Lustrous). | Keep uppercase on the card face as a label and title case on the page; if you want one rule, use title case in both places. |
| Role case | Page facts line shows Umbra  -  light-bearer  -  Prism: family and rarity title case, role lower case. | Title-case the roles (Cutter, Light-bearer) or lower-case all three; I recommend title case for roles. |
| Compact stat | Card face can show LV 3 - 50% and drops the word BOND, while the page shows LV 3 - BOND 50%. | Keep BOND on the card face for levels 1 to 99 where the full line fits 108 px; keep the compact line only for 3-digit levels. |
| Hint case | Hints are lower case (tap a card to flip, her card is yours  -  tap to skip) while buttons and titles are upper case. | Keep sentence case for hints and upper case for buttons and titles, and write that rule in the UI spec. |
| Dash spacing | Find prompt uses a single-space dash (Take Name - S Prism); reveal, cinema, facts and world labels use two-space dashes (  -  ). | Use the same two-space dash in the find prompt. |
| Placeholder style | Locked cards use short marks (? ? ?, ?, LOCKED, HIDDEN) while missing data uses words (Unknown girl, No ability recorded.). | Keep short marks for locked cards and words for missing data; confirm you want both styles. |
| Heritage wording | Heritage labels include White, Irish pale beside White, pale and Mixed, Black and White. | Review heritage wording with you; this pass changed only Black and White capitalization. |

## How to re-run

`python3 scripts/test/card_text_audit.py --write` rebuilds this doc from the real code.
`python3 scripts/test/card_text_audit.py --json` prints the full audit as JSON.

