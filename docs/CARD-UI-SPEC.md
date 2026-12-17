# CARD-UI-SPEC - the numbers to build to

The second half of the card work. `docs/CARD-UI-RULES.md` says what is wrong and why; this page is
the build sheet: every font, every size, every offset, at **320 px** wide. If a number is not here,
it is not decided yet - do not invent one.

Written 12 Dec 2026. The build side owns `src`; this side does not edit it.

## 0. The fonts, exactly

Roblox's `Enum.Font` list, as of 12 Dec 2026 ([Font enum](https://create.roblox.com/docs/reference/engine/enums/Font)):

| use | font | why this one |
|---|---|---|
| card name, card title, button number | **`Enum.Font.BuilderSansBold`** | built in, still current, a real bold without the rounded Cartoon look |
| second line, rarity word, button label, filters | **`Enum.Font.BuilderSans`** | the same family, so the two lines sit together |
| the level or count on a card | `Enum.Font.BuilderSansExtraBold` | one weight heavier than the name, for digits only |
| never | `Gotham`, `GothamMedium`, `GothamBold`, `Arial` | removed from the enum; they map to Montserrat and Arimo today, so the file and the screen disagree |

Every `TextLabel` and `TextButton` sets `Font` by name. No default font is left to inherit.

## 1. The card, at 320 px wide

| property | value |
|---|---|
| card size | **72 x 130** px |
| corner radius | **8** px (`UICorner.CornerRadius = UDim.new(0, 8)`) |
| background | **`#12100E`**, `BackgroundTransparency = 0` |
| inner padding | **6** px on all four sides (`UIPadding`, each `UDim.new(0, 6)`) |
| gap between cards | **6** px both ways |
| columns at 320 px | **3**. The grid is 3 x 72 + 2 x 6 = 228 px inside a 296 px area; 4 columns need 306 px, so 4 only at 360 px and wider |
| art window | 60 x 56 at 6, 6 inside the card: the full width inside the padding, the top two thirds of the card (a 60-wide, 56-tall `ImageLabel`) |
| footer plate | 60 x 62 at 6, 62, `#1C1916`, one step lighter than the card |
| name | **16, then 14, then 13** px, `BuilderSansBold`, `#F5F1E6`, up to **two lines**, wrapped, **never truncated**: the largest size in `CardArt.NAME_SIZES` whose whole name fits the 56 x 34 row wins, measured with `TextService:GetTextSize` |
| second line (rarity word) | **12** px, `BuilderSans`, `#CEC6BA`, one line, second footer row at y 96 |
| level | **12** px, `BuilderSansExtraBold`, `#CEC6BA`, one line, third footer row at y 110 |
| row spacing | the three footer rows are 34, 14 and 14 px tall at y 62, 96 and 110: no row overlaps another and the last one ends 6 px above the card edge |
| layer order | card, footer, art, edge band, shape token, name, rarity word, level |
| a slot smaller than the card | **never** scales the card down: a card under 72 x 114 keeps scale 1 and the panel drops to two columns |
| `TextScaled` | **off on every label.** A card must follow the player's Text Size setting |
| `UITextSizeConstraint` | none on a card; it stops the player's setting from applying |

## 2. What sits where on the card

Read as the card's own 72 x 88 box, x across and y down:

| element | rect | notes |
|---|---|---|
| **art window** | x 6..66, y 6..62 | 60 x 56, `ScaleType = Crop` |
| **footer plate** | x 6..66, y 62..124 | 60 x 62, `#1C1916` |
| **name** | x 10..66, y 62..96 | 34 px for two lines of 16, 14 or 13 px; starts 4 px right of the edge band so the band is never covered; the whole name is always drawn |
| **second line** (rarity word) | x 10..66, y 96..110 | 12 px |
| **level** | x 10..66, y 110..124 | 12 px `BuilderSansExtraBold`, printed as `LEVEL 7`; no chip in the corner any more |
| **rarity edge band** | x 6..9, y 6..124 | 3 px wide, full height inside the padding, in the rank colour |
| **shape token** | x 56..66, y 6..16 | 10 x 10, in the rank colour, top-right over the art |

## 3. The rarity cue, in full

Not gold, not rainbow. Three cues at once, and they agree:

| rarity | edge band and token colour | hex | shape token |
|---|---|---|---|
| C | light slate | `#CED4D6` | **square**, 10 x 10 |
| B | leaf | `#8ACE78` | **circle**, 10 across |
| A | turquoise | `#4EE0E6` | **triangle**, 10 wide, 10 tall |
| S | violet | `#B084F2` | **diamond**, 10 across |
| SS | white | `#FFFFFF` | **ring**, 10 across, 3 px stroke, transparent centre |

The word ("RARE", "MYTHIC") is the second line, 12 px, in the same colour as the band. A player who
cannot see colour still gets the shape; a player who cannot see either still gets the word.

Gold (`#F0C060` and its neighbours) is banned on a card: it is the frame colour of doors, rims and
the town, so on a card it says "one of many", not "rare".

## 4. The collection page at 320 px

| property | value |
|---|---|
| page margins | **12** px left and right (`HudLayout.MARGIN`) |
| title | 16 px `BuilderSansBold`, 20 px tall, 12 px from the top |
| filter row | 12 px `BuilderSans`, 16 px tall, **44** px tap height, 6 px gaps |
| section header (rarity name and count) | 12 px `BuilderSansBold`, 18 px tall, 8 px above the grid |
| grid | 3 columns at 320; 4 at 360 and wider; 5 at 480 |
| scrolling | one vertical `ScrollingFrame`, `ScrollBarThickness = 4`, 6 px right padding |
| the bottom bar | starts 12 px above the screen bottom and never covers the last grid row: the grid's canvas inset keeps **60** px clear at the bottom |

## 5. The bottom bar, exactly

`HudLayout.bottomBar` already computes this; the spec fixes the numbers so a rewrite cannot drift:

| property | value | formula in the code today |
|---|---|---|
| buttons | **5** | `#HudLayout.BUTTONS` |
| button side | `min(short * 0.26, 92)`, floor **44** | `side = math.min(side, MAX_BUTTON, short * 0.26)`; if under 44, the gap gives way first |
| gap | `clamp(short * 0.02, 6, 10)` → **6** at 320 | `gap = math.clamp(short * 0.02, GAP_MIN, GAP_MAX)` |
| margin | **12** px each side | `HudLayout.MARGIN` |
| row share | **0.96** of the width, margins first | `available = math.min(vp.w * BAR_SHARE, vp.w - margin * 2)` |
| label | **12** px `BuilderSans`, one line, display name only | `HudLayout.displayName` |
| count or level inside a button | **14** px `BuilderSansBold`, one line **above** the label | new; never in the same line as the label |
| touch target | **44 x 44** px minimum | `HudLayout.MIN_TOUCH` |
| the three money chips above the row | 14 px `BuilderSansBold` number, 12 px `BuilderSans` name, 6 px apart, 12 px margins | the part the owner already liked; keep its shape |
| the button plate | solid **`#101318`** to **`#1E242D`** (a 90 degree gradient), `BackgroundTransparency = 0` | pass 152: a button never shows the world through itself |
| the button outline | **2** px **`#F2E7CE`**, `ApplyStrokeMode = Border` | the light line is the one that survives a bright sky |
| the button halo | a **6** px larger plate **3** px left and **1** px down, `#060709` at 25% | a dark halo, about 15:1 on a bright sky, where the light outline is only 1.1:1 |
| the label colour | **`#F5F1E6`**, 12 px `BuilderSans` | 13:1 on the plate, up from about 5:1 in the tint |
| a button that is not built yet | its own name stays readable and the word **SOON** replaces the icon at 14 px `BuilderSansExtraBold` | pass 152, was "PARTY - SOON" at 12 px on a see-through plate |

## 6. The bag panel, the same width rules

| property | value |
|---|---|
| panel | **`min(340, screen - 24)`** px wide: 340 on a normal phone, **296 px at 320 px**, 12 px clear on each side. No `UIScale` |
| close buttons | **100 x 26**, one at the top right and one at the bottom right, each 6 px inside the panel edge |
| row text | 16 px `BuilderSansBold` for an item name, 12 px `BuilderSans` for its count |
| row height | **44** px minimum |
| the bag content | no gems line in v650 (the GEMS panel owns gems); the bag slots stay at least 4 px clear of both close buttons |
| ways out | a close button, tap outside, Escape, the bag key again |

The owner's word of 13 Dec 2026 set the bag and the close button: the bag fits the screen, at most
340 px and 12 px clear on each side, so it is **296 px at 320 px**; and the close is **100 x 26**,
not 44 x 44. 44 px is the floor for a grid slot a thumb taps and for the bottom bar, never for the
close button. Every panel a player closes uses the same close, from `Shared/CloseButton`.

## 7. Contrast

| text | colour | on | minimum |
|---|---|---|---|
| name | `#F5F1E6` | `#12100E` | **7:1** |
| second line, rarity word | rank colour | `#12100E` | **4.5:1** |
| button label | `#F5F1E6` | `#1E1B18` | **4.5:1** |
| count chip digits | `#12100E` | rank colour at 90% | **4.5:1** |

The current name already reads about 9:1 in the capture, so it passes. The 9 px tag fails on size,
not on contrast - do not "fix" it with a brighter colour.

## 8. Done, when all of these are true

1. The card is **72 x 130**, 3 columns at 320, 6 px padding, 6 px gaps, and a card never draws under
   that size: a panel too narrow for 3 columns gets 2 columns.
2. Her name is **always readable in full**: 16 px, then 14, then 13, in a two-line row, never cut. The
   rarity word and the level are **12 px**. The art window is **60 x 56** and the footer is three rows
   that never overlap or clip.
3. No label on a card or in the bar is under **12 px**, and no `Gotham` or `Arial` is left in the
   card, the bag or the bar.
4. The rarity band, the shape token and the word are all present and agree.
5. No gold on any card.
6. The bar is 5 buttons, 44 px, 6 px gap, 12 px margin, label 12 px with the count at 14 px above it.
7. One real phone-width screenshot at 320 px, in `captures/`, with the card at 1:1 next to a tape
   measure of the text height. The bag is 340 px wide there, 10 px off each side, with a 100 x 26
   close button at the top and another at the bottom.

## 9. Where this lands in the contract

`docs/UI-CONTRACT.md` carries two card rows, both measured off `src` by `scripts/test/test_ui_contract.py`:
`card-size` (**72 x 114**) and `card-art` (**60 x 56 at 6, 6**). A row goes green only when the code
matches it; no one changes a row to match the code. The name, the rarity word and the level are checked by
`scripts/test/test_card_plate.py`, which reads every rect and size out of `CardArt.luau`.

## 10. Changes in pass 150

The owner's word of 13 Dec 2026: "the card looks smaller then it was and even less detail, i feel like
the bottom half is gone". The card is taller (**114**, was 88), the art window fills the full width and
the top two thirds (**60 x 56**, was 60 x 44), the footer is three rows and the corner chip is gone: the
level is the third row. The contract's `card-size` row moved from 72 x 88 to 72 x 114 for the same reason.

## 11. Changes in pass 151

The owner's word of 13 Dec 2026: a card that cuts her name is still a failure, and her name is the one
thing he reads. So the name row is two lines tall (**56 x 34** at y 62) and the card grew from 114 to
**130** to hold it: the rarity word moved to y 96 and the level to y 110. The name takes **16**, then
**14**, then **13** px - whichever size draws the whole name inside the row, measured with
`TextService:GetTextSize`, with the widest single word checked too so no word runs past the edge. The
label is wrapped and its truncation is off, so a long name reads on two lines rather than losing letters.
The art window is unchanged at **60 x 56 at 6, 6**, and so is its `card-art` contract row.

## 12. Changes in pass 230 - card look redesign

Master's words of 17 Dec 2026: "the card is too thin idk maybe look more like a Pokemon or yugioh"
and "make the card look better not the picture of the girl but like how the card looks". Research
in `docs/CARD-LOOK-RESEARCH.md` (Pokemon TCG, Yu-Gi-Oh!, Roblox card and inventory games). The
girl's portrait art, the 22 uploaded picture ids, the fallback face and the 72 x 130 card size
are unchanged; the frame and the anatomy around them changed.

| property | value |
|---|---|
| frame plate | `#362F28` (`FRAME`) behind the same 8 px corner, one frame shape for every girl |
| frame rim | 2 px `UIStroke` in Border mode, `#6E675C` (`FRAME_RIM`), `CardArt.FRAME_W = 2` |
| inner hairline | 1 px frame at 2, 2 (68 x 126), stroke `#171310` (`FRAME_INK`) |
| art window | unchanged 60 x 56 at 6, 6; 1 px `#171310` art edge; her drawn face is built first and the picture sits over it |
| name bar | 60 x 34 at 6, 62, `#2A2420` (`NAME_BAR_INK`), with a 60 x 1 rule at 6, 95 in `#6E675C` |
| rarity strip | 60 x 14 at 6, 96, `#191614` (`RARITY_BAR_INK`); the rarity word stays 12 px in the rank colour |
| stat strip | 60 x 14 at 6, 110, `#131110` (`STAT_BAR_INK`); the level stays 12 px |
| name label | same 56 x 34 row at 10, 62, now vertically centred in the name bar |
| layer order | card plate and rim, frame hairline, footer plate, name bar, name rule, rarity strip, stat strip, art window, band, token, name, rarity word, level |
| rarity cue | unchanged and subtle: 3 px rank edge band, 10 x 10 shape token, rarity word; no gold, no purple frame, no effect ring or foil, no per-rarity frame shape |
| description page | `CardArt.page` (expanded description under the girl card): 2 px rim on `#12100E`, name bar with a 2% rank band, ability pill, framed description box 92% x 29% at 4%, 32%, stat strip 92% x 23% at 4%, 64% with gem/trade/rank and `LEVEL n - BOND p%`, heritage line at 7%, 89% |
| layout | approved layout kept: girl card above the expanded description; a slot under 72 x 130 never scales the card down and the panel uses two columns (`HudLayout.cardColumns`); companion card stays hidden by default, B shows or hides it |

The page `TextScaled` rule is unchanged: only the page's `text()` helper sets `TextScaled = true`;
no card face label is scaled. The proof for this pass is `captures/card-look-redesign/proof.md`
with two synthetic SVG mockups; it is TEST ONLY, 0 Studio Play frames.

## 13. Changes in pass 231 - floating cards wider (Yu-Gi-Oh! / Pokemon layout)

Master's words of 17 Dec 2026: "the floating cards need an update. Make them wider and more
like Yu-Gi-Oh or Pokemon cards, and make them look nice." The lane starts again from the
restored v794 baseline. Research is in `docs/CARD-LOOK-RESEARCH.md` (fresh sources read
2026-12-17). The portrait art, the 22 uploaded picture ids and the fallback face stay.

| property | value |
|---|---|
| card face | **96 x 140** px (ratio 0.686, the Yu-Gi-Oh! ratio; Pokemon is 0.716), 8 px corner |
| frame | plate `#362F28` (`FRAME`), 2 px Border `UIStroke` `#6E675C` (`FRAME_RIM`), inner 1 px hairline at 2, 2 (`FRAME_INK`) |
| title bar | 84 x 32 at 6, 6, `#2A2420` (`TITLE_BAR_INK`), 1 px rule at 6, 37; name 76 x 32 at 10, 6, 16 / 14 / 13 px `BuilderSansBold` wrapped, measured, never cut |
| art window | 84 x 50 at 6, 40, 1 px art edge; 54 x 50 portrait stage keeps her face from stretching; her face is drawn first and the picture sits over it |
| rarity strip | 84 x 14 at 6, 91, `#191614` (`RARITY_BAR_INK`); rarity word 12 px `BuilderSans` in the rank colour; static 1 px `Rarity shine` at 6, 91 in rank colour, 35% transparent |
| text box | 84 x 28 at 6, 106, `#131110` (`TEXT_BOX_INK`) with a 1 px border; ability name 12 px `BuilderSansBold` at 10, 107, 76 x 13 |
| stats | `LV n  -  BOND p%` 12 px `BuilderSansExtraBold` `#CEC6BA` at 10, 121, 76 x 13; level and bond sanitized, bond clamped 0..1 |
| rarity cue | 3 px rank band at 6, 6 (128 tall), 10 x 10 shape token at 80, 40 on the art corner, rarity word, static shine line; no gold, no purple frame, no rainbow, no halo, no animated effect |
| layout | grid cells and party edge use `CardArt.W` / `CardArt.H`; columns come from `CardArt.columns(width, gap)` (2 at 320, 3 at 360, 4 at 480, 5 at 568); companion billboard 3.0 wide by 3.0 x H / W tall; reveal box 150 wide to 264 wide on the card ratio |
| description page | `CardArt.page`: 2 px rim, name bar with rank band, ability pill, framed description box, stat strip (facts + `LV n - BOND p%`), heritage line |

The proof for pass 1 is `docs/CARD-AUDIT-PASS1.md` with synthetic SVG mockups in
`captures/card-audit-pass1/`; it is TEST ONLY, 0 Studio Play frames.

## 14. Changes in pass 232 - floating cards pass 2 polish (TEST ONLY)

Pass 2 keeps every pass 1 rect, 96 x 140 face, one 8 px frame shape, one `TextScaled = true` in
the page `text()` helper, and the neutral stone rules. It adds quiet card polish:

| property | value |
|---|---|
| text-box divider | `TEXT_RULE` 76 x 1 at 10, 120 in `FRAME_INK`, between ability (ends 120) and stat (starts 121) |
| title bar depth | `TITLE_HIGHLIGHT` 84 x 1 at 6, 6 in neutral `#4E463E`; static `Title bevel` `UIGradient` on the title bar (`#3A322C` to `#26211D`, rotation 90) |
| frame foot / art | `FRAME_FOOT` 84 x 1 at 6, 135 in `FRAME_INK`; `ART_INSET` 80 x 46 at 2, 2 with 1 px `FRAME_RIM` hairline; static `Art depth` gradient `clothOf(g)` to `INK`; `ART_FLOOR` 84 x 2 at 6, 88 at 0.35 transparency |
| rarity strip | `RANK_BADGE` 14 x 14 at 72, 91, 12 px `BuilderSansBold` rank letter (`C` / `B` / `A` / `S` / `SS`); `SHINE_TIP` 20 x 1 at 70, 104 at 0.55 transparency; `RARITY_EDGE` 84 x 1 at 6, 104 in `FRAME_INK`; static `Rarity bevel` gradient (`#201C19` to `#141210`, rotation 0) |
| token | `TOKEN_PLATE` 14 x 14 at 78, 38, `TITLE_BAR_INK`, radius 1.0, 1 px `FRAME_RIM` border, ZIndex 3 under the 10 x 10 token |
| text inks | name `PAPER #FCF8EE` (252, 248, 238), stat `LINE_INK #E0D9CE` (224, 217, 206); name stroke `TITLE_BAR_INK` at 0.6 transparency; rank colours unchanged |
| small-screen stat | `statText(level, bondPercent)` measures `LV n - BOND p%` with `TextService:GetTextSize` (pcall) against `STAT.w` (76); short fallback `LV n - p%` (fits 100%) |
| tap page | level / bond guards, `Bond track` 0.82 x 0.022 at 0.09, 0.86 `RARITY_BAR_INK`, `Bond fill` clamped raw bond in rank colour, `Bond line` `LV n - BOND p%` at 0.09, 0.888 in `BuilderSansBold` `PAPER`; heritage at 0.09, 0.94 size 0.82 x 0.05; 1 px rank-colour `Ability pill edge`; `Page title highlight` at 0.06, 0.04 size 0.88 x 0.005; 1 px `FRAME_RIM` `Page stat strip edge` |
| grid guard | `CardArt.columns(width, gap)` keeps pinned `tonumber(gap) or 6`, then NaN / infinite / negative gap falls back to 6; `math.huge` width returns 2 |
| finish | all polish is static: no tween, no animated finish, no gold / purple frame / rainbow / halo / glow; pass 2 proof is text and tests only, no Play frames |

The proof for pass 2 is `docs/CARD-AUDIT-PASS2.md`; it is TEST ONLY, 0 Studio Play frames, with the
Studio Play checklist still owed on TahaLaptop.

## 15. Changes in pass 3 - floating cards in the world, grid, edge, reveal and page polish (TEST ONLY)

Pass 3 keeps every pass 1 and pass 2 rect, the 96 x 140 face, one 8 px frame shape, one
`TextScaled = true` in the page `text()` helper, BuilderSans fonts only, neutral stone inks and
the static polish rules (no tween, no animated finish, no gold / purple frame / rainbow / halo /
glow). It adds:

| property | value |
|---|---|
| billboard (`GirlCompanions`) | redraw signature includes name, rarity, zone and `CardArt.artId(girl)`; unmet card resets to base `CARD_W_SCALE` x `CARD_H_SCALE` (3.0 x 4.375); static `Card back` plate 1.04 x 1.03 centred at 0.5, 0.5, `#12100E` at 0.35 transparency, radius 0.08, ZIndex 0 behind the holder |
| collection grid | `Header rule` 1 px at y 20, full width, `#463E3A` at 0.25 transparency, ZIndex 31 between header and grid; `scrollPad.PaddingBottom = UDim.new(0, 12)` beside 6 px right pad; `gridW` also falls back to `ViewportSize.X - MARGIN * 2 - 6` (290 / 330 / 450 / 538 at 320 / 360 / 480 / 568) |
| party edge | `Title rule` 1 px at y 16 across the edge, `#6E675C` at 0.35 transparency, ZIndex 1; initial `edge.Visible = false`, `drawEdge` sets `edge.Visible = #others > 0`; `edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd` |
| reveal | ease-out `grow = 1 - (1 - grow) * (1 - grow)` after the 0.45 s base, 150 -> 264 px width kept; name block 68 px at y -112 to -44, 32 px side inset, `TextWrapped = true`, bottom-centred, 20 px below chip; chip 220 x 42 with `TextTruncate.AtEnd` and 1 px `#6E675C` `UIStroke` at 0.25 transparency |
| tap page | `Bond track` and `Bond fill` full `UICorner` radius `UDim.new(1, 0)`; static `Page title bevel` `UIGradient` on `Page title bar` (`#3A322C` to `#26211D`, rotation 90); `Heritage rule` scale (0.09, 0.934) size (0.82, 0.004) in `FRAME_RIM`, ZIndex 3, only inside the heritage guard |
| rarity shine / badge | `SHINE_NOTCH` 1 x 4 at 69, 100 in rank colour at 0.55 transparency, ZIndex 4, meeting the sheen at y 104; `Rank tick` 1 x 8 at 69, 94 in `FRAME_RIM` at 0.4 transparency, ZIndex 4, between rarity word and `Rank` badge; single `Rarity shine` kept |
| token | transparent `Plate ring` 10 x 10 at 2, 2 inside `Token plate` (14 x 14 at 78, 38), ZIndex 4, 1 px `rank.colour` `UIStroke` at 0.65 transparency, Border mode |
| stat / names | `statText` returns `L%d %d%%` when `level > 99`, keeping measured `LV n - BOND p%` and compact `LV %d - %d%%`; `displayName` is cleaned with `string.gsub(displayName, "%c+", " ")` before measuring and drawing |
| guard | pass 3 round 20 checks BETA / map parity for all three card files, no lowercase `rainbow` / `halo` / `glow`, no `TweenService` / `TweenInfo`, no `UITextSizeConstraint` instance, BuilderSans only, one `TextScaled = true` in `CardArt`, 20 round tests present |
| proof | pass 3 proof is `docs/CARD-AUDIT-PASS3.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 3 is `docs/CARD-AUDIT-PASS3.md`; it is TEST ONLY, 0 Studio Play frames.

## 16. Pass 4 - depth, clarity and edge cases (TEST ONLY)

Pass 4 adds only static marks on the same stone card and keeps every pass 1 to 3 number.

| area | pass 4 decision |
|---|---|
| card frame | static `Frame bevel` `UIGradient` on the face root, `#3E3630` to `#2B2521`, rotation 90, after the corner and before the rim; no tween |
| art window | 1 px `Art top` line at 6, 40, width 84, `FRAME_RIM` at 0.55 transparency, ZIndex 3 |
| rank badge | `Badge edge` `UIStroke` on `rankBadge` in `rank.colour`, thickness 1, 0.55 transparency, Border mode |
| rarity word | dark `TITLE_BAR_INK` text stroke on the rarity word at 0.7 transparency |
| rarity band | `CardArt.BAND_FOOT = { x = 6, y = 134, w = 3, h = 1 }`, `Band foot` in `rank.colour` at 0.45 transparency, ZIndex 4 |
| card back | neutral `#6E675C` `Back edge` `UIStroke` on `Card back`, thickness 1, 0.6 transparency, Border mode; transparent `Back inset` at 0.9 x 0.92 centred, radius 0.07, ZIndex 0, 1 px `#362F28` `UIStroke` at 0.5 transparency |
| grid / party edge | `gridW = math.max(1, gridW)` after the viewport fallback before `CardArt.columns`; dark `#14110F` stroke on the PARTY edge title at 0.5 transparency after parent |
| reveal | dark `#08060A` stroke on the reveal name at 0.35 transparency; hint line size `(1, -32, 0, 20)`, explicit centre alignment and `Enum.TextTruncate.AtEnd` |
| tap page | `Page band foot` at scale (0.02, 0.955) size (0.025, 0.005) in `rank.colour` at 0.4 transparency, ZIndex 3; `Page divider` at (0.06, 0.178) size (0.88, 0.004) in `FRAME_RIM` at 0.45 transparency, ZIndex 2; `facts` stroke in `RARITY_BAR_INK` at 0.5 transparency; heading text cleaned with `%c+` to spaces and `Enum.TextTruncate.AtEnd` |
| edge cases | tap page rarity key type-checked to `"Rough"` fallback; level capped at 999 on face and page; `artId` rejects `nil`, NaN, infinity and other non-string/non-number ids; whitespace-only names return `CardArt.NAME_MIN`; `abilityParts` takes string only and cleans control runs |
| guard | pass 4 round 20 checks BETA/map parity for CardArt, GirlCardsClient and GirlCompanions, no lowercase `rainbow` / `halo` / `glow`, no `TweenService` / `TweenInfo`, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true` in `CardArt`, static element names and 20 round tests |
| proof | pass 4 proof is `docs/CARD-AUDIT-PASS4.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 4 is `docs/CARD-AUDIT-PASS4.md`; it is TEST ONLY, 0 Studio Play frames.

## 17. Pass 5 - billboard size, phone widths, rank clarity and edge cases (TEST ONLY)

Pass 5 keeps every pass 1 to 4 number and adds static clarity, responsive guards and safe text fallbacks.

| area | pass 5 decision |
|---|---|
| billboard back | `Back drop` frame behind `Card back`, 1.08 x 1.08 centred, `#0C0A0E` at 0.55 transparency, radius 0.09, ZIndex 0; existing back size, edge, inset and holder stay |
| rarity / rank | unknown rarity word shows `ROUGH` while the rank falls back to Rough; `rankBadge.TextSize = 10` for two-letter ranks; `TITLE_BAR_INK` stroke on `rankBadge` at 0.65 transparency |
| face text | non-string name shows empty; NOT MET zone name cleans `%c+` to spaces |
| tap page text | non-string heading shows empty; sentence is a string-only control-cleaned value; non-string heritage returns the page early and string heritage cleans control runs; facts uses cleaned string family and role with canonical rarity label (`Rough` fallback) |
| bond | `CardArt.bondFraction(value)` converts 0..100 with `tonumber`, NaN and infinity guards and clamps 0..1; used by GirlCardsClient edge and grid and GirlCompanions billboard |
| reveal | name is string-only control-cleaned before upper-case; chip name is string-only control-cleaned with girlId fallback; reveal name has End truncation; reveal card width clamps to camera viewport width minus 40 and `(height - 150) * W / H` with 320 x 480 fallbacks |
| grid / party edge | party edge trims slots to `max(1, floor((viewH - 30) / (H + 10)))` with 480 fallback; collection scroll keeps `max(80, screenH - scrollY - 60)` height and guards NaN screen width; filters rebind to new cameras and disconnect the old viewport signal |
| card fit | `fit()` returns scale 1 when a slot axis is NaN, before the pinned small-slot guard |
| guard | pass 5 round 20 checks BETA/map parity for all three card files, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true` in `CardArt`, pass 5 markers and 20 round tests |
| proof | pass 5 proof is `docs/CARD-AUDIT-PASS5.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 5 is `docs/CARD-AUDIT-PASS5.md`; it is TEST ONLY, 0 Studio Play frames.

## 18. Pass 6 - billboard contrast, frame depth, rank clarity and phone fit (TEST ONLY)

Pass 6 keeps every pass 1 to 5 number and adds static depth lines, contrast rims, rank clarity on the tap page and safer phone-width and bad-data guards.

| area | pass 6 decision |
|---|---|
| billboard | `Back drop edge` neutral RGB 110, 103, 92 1 px stroke at 0.7 transparency on `Back drop`; billboard redraw signature also covers family, role, crest, style, ability, level and colour fields |
| frame depth | `Frame side` at x 93 y 6, 1 x 128, `FRAME_RIM` 0.65 transparency z2; `Frame top` at x 2 y 2, 92 x 1, `FRAME_RIM` 0.7 transparency z2; same 8 px frame shape |
| tap page rank | `Page rank badge` at scale x 0.72 y 0.21 w 0.21 h 0.09, `RARITY_BAR_INK` fill, `rank.colour` 1 px stroke, corner 4, centered `rank.rank` in BuilderSansExtraBold with dark stroke; `Bond track edge` `FRAME_RIM` 1 px at 0.4 transparency |
| shared text | `safeText(value)` accepts strings and finite numbers, else empty; `text()` and `line()` assign `t.Text = safeText(value)` |
| data guards | `clothOf` falls back to `INK` and `trimOf` to `FRAME_RIM`; `abilityParts` accepts a colon split only when head has `%S`; blank string face name falls back to string girl id while non-string name stays empty |
| party edge / grid | party edge keeps pinned fit block and adds `edgeTop = 96 + 20` cap `maxFit` before drawing; `layoutFilters` falls back to 320 for screen width under 1 or infinite; tier headers set `TextTruncate.AtEnd` |
| reveal | Escape skips beside tap and Space; blank cleaned name falls back to upper girl id; chip width clamps 140..220 at camera width minus 28 with 320 fallback; name size 20 under 300 px, 23 under 360 px, else 26 px; new reveal disconnects old `cinemaConn` heartbeat |
| heritage / fit | space-only heritage returns page before the rule; card `fit()` keeps scale 1 when a slot axis is `math.huge` after NaN and small-slot guards |
| guard | pass 6 round 20 checks blank name fallback plus BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true` in `CardArt`, pass 6 markers and all 20 round tests |
| proof | pass 6 proof is `docs/CARD-AUDIT-PASS6.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 6 is `docs/CARD-AUDIT-PASS6.md`; it is TEST ONLY, 0 Studio Play frames.

## 19. Pass 7 - card back rim, rank plate, phone fit and bad data guards (TEST ONLY)

Pass 7 keeps every pass 1 to 6 number and adds a visible card back rim, a solid rank plate, a scroll bottom clamp and wider bad-data guards.

| area | pass 7 decision |
|---|---|
| billboard back | `Back rim line` inside `Card back` at 0.985 x 0.99 scale, corner 0.07, `Back rim edge` neutral RGB 110, 103, 92 1 px stroke at 0.55 transparency, after `Back edge` and before `Back inset` |
| rank badge | `rankBadge` gets `TITLE_BAR_INK` fill at 0 transparency and a 2 px `UICorner` after `rankBadge.ZIndex = 5`, keeping the rank edge, 10 px double-letter size and dark stroke |
| numbers | `bondFraction` returns 0 for values that are not string or number; `safeNumber` accepts numbers and numeric strings for draw count and bond; tap page copies `opts` with bad `count` or `bond` set to nil before pinned lines; `columns` sets gap 6 unless string or number |
| state | Changed and Reveal events and companion Changed replace state only for a table; State fetch replaces state only for a table; companion `partyList` returns a table or empty and `partyKey` stringifies ids; `girlById` in both clients uses a table or empty girls list and skips non-table rows; `drawPageNow` builds a clean girls list; `drawEdge` and R rotate guard party tables |
| phone width | `layoutFilters` treats infinite height as 480 and clamps `scrollY` to `max(52, screenH - 140)` before computing scroll height; party edge caps `maxFit` at 3 slots; button `AutoButtonColor = false` on party edge and grid card buttons |
| reveal | `announceCard` returns early when girl id is not string or number |
| guard | pass 7 round 20 checks gap guard plus BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true` in `CardArt`, pass 7 markers and all 20 round tests |
| proof | pass 7 proof is `docs/CARD-AUDIT-PASS7.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 7 is `docs/CARD-AUDIT-PASS7.md`; it is TEST ONLY, 0 Studio Play frames.

## 20. Pass 8 - distance depth, plate highlights, short phones and safe names (TEST ONLY)

Pass 8 keeps every pass 1 to 7 number and adds distance shadow and lip lines, quiet plate top highlights, tighter short-phone scroll and edge limits, safe slot names and wider odd-data guards.

| area | pass 8 decision |
|---|---|
| billboard distance | `Back shadow` outer neutral frame 1.14 x 1.12 at 0.72 transparency and corner 0.1 behind `Back drop`; card face `Frame base` 84 x 1 at 6, 136, 0.65 transparency, after `Frame foot` |
| plates | card `Badge top` 12 x 1 inside rankBadge at 1, 1, 0.35 transparency, ZIndex 6; `Rarity lip` 84 x 1 at 6, 103, 0.6 transparency, ZIndex 4; tap page `Page rank top` 0.84 x 0.12 scale inside pageRank, 0.35 transparency, ZIndex 6 |
| short and narrow phones | `minScrollH = math.max(24, screenH - scrollY - 16)` clamps scroll after pass 7 clamp; grid width NaN or math.huge falls back to 320; party edge clears and hides when `viewH < edgeTop + CardArt.H`; edge and grid slot names use safe slotId `?` for bad ids |
| safe state | grid tap uses local party table or empty; all three `PartyFn` replies restore previous state unless table; boot log counts girls from a table and joins safe party ids; `CardArt.safeRow` copies a row and nils non-Color3 colour fields for draw and page |
| odd names and data | tap page blank string name falls back to safe id; reveal chip whitespace name falls back to safe id; card face blank string name falls back to finite numeric id; `awaitsPicture` rejects non-table; `cleanArtId` and `columns` width guard types before tonumber |
| guard | pass 8 round 20 checks BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true`, pass 8 markers and all 20 round tests |
| proof | pass 8 proof is `docs/CARD-AUDIT-PASS8.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 8 is `docs/CARD-AUDIT-PASS8.md`; it is TEST ONLY, 0 Studio Play frames.

## 21. Pass 9 - sky and stone edges, plate finish, narrow edge and odd-data safety (TEST ONLY)

Pass 9 keeps every pass 1 to 8 number and adds outer shadow and plate edge lines, a narrow-viewport party edge guard and safe fallbacks for more odd rows and ids.

| area | pass 9 decision |
|---|---|
| billboard and frame | `Back shadow edge` neutral stone UIStroke 1 px on Back shadow at 0.85 transparency; card `Frame base edge` 84 x 1 FRAME_INK at 6, 137, 0.5 transparency; `Title base` 84 x 1 FRAME_INK at 6, 38, 0.55 transparency |
| plates | card `Badge foot` 12 x 1 FRAME_INK inside rankBadge at 1, 12, 0.55 transparency; page `Page rank foot` 0.84 x 0.12 scale TITLE_BAR_INK at 0.08, 0.8, 0.55 transparency; `Bond fill top` 1 px inside bondFill, 0.55 transparency; `Page title base` 0.88 x 0.004 at 0.06, 0.164; `Page band cap` 0.025 x 0.005 at 0.02, 0.04; `Page stat top` 0.92 x 0.1 at 0.04, 0.08; `Description top` 0.92 x 0.02 at 0.04, 0.04 |
| narrow phone edge | party edge reads viewW with NaN, below 1 and math.huge guards, then clears cards when viewW < CardArt.W + 4 + HudLayout.MARGIN after maxFit trim and before the short-height clear |
| safe rows and ids | `safeRow` checks short `trim` and `eye` as well as the long and short colour fields; page heading fallback for non-string names; reveal cinema fallback and chip fallback safe for whitespace or table ids; announceCard rejects NaN or infinite numeric ids; blank string slot ids use `Slot ?` and `Card slot ?`; uploaded art ids normalized to finite positive whole numbers at load; blank family, role and zone use `?` |
| guard | pass 9 round 20 checks BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true`, pass 9 markers and all 20 round tests |
| proof | pass 9 proof is `docs/CARD-AUDIT-PASS9.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 9 is `docs/CARD-AUDIT-PASS9.md`; it is TEST ONLY, 0 Studio Play frames.

## 22. Card look pass 2 - art corners, binder mounts, flip detail (TEST ONLY)

Master's card look job, repo side only (0 Studio Play frames; real Play picture still owed on
TahaLaptop). Extra research is in `docs/CARD-LOOK-RESEARCH.md` section 7; close-out is
`docs/CARD-LOOK-REDESIGN.md`.

| area | pass 2 decision |
|---|---|
| card face | four static `Art corner` brackets in `FRAME_RIM` at 0.35 transparency inside the 84 x 50 art window; all existing 96 x 140 anatomy, 8 px frame shape, portrait fallback and 22 picture ids kept |
| collection | `Card mount` binder sleeve behind each grid card, `CardArt.W + 4` x `CardArt.H + 4` at -2, -2, dark neutral fill, 10 px sleeve corner, 1 px stone rim; lead girl gets a 2 px cream rim; page `Binder depth` gradient; hint "tap a card to flip" |
| flip detail | tap a met girl leads with her and opens `Card detail`: stone panel, 2 px rim, 1 px hairline, CLOSE button, scrolling body, full card on top and `CardArt.page` below with an 8 px gap; tap outside, CLOSE and Escape close |
| 320 / 720 fit | `detailMetrics(viewW, viewH)`: 320 x 568 -> panel 296 x 544, card 128 x 187, page 268 x 280; 720 x 1024 -> panel 420 x 700, card 188 x 274, page 392 x 333; card never under 96 x 140, page never under 267 px tall (bond row >= 12 px), shorter screens scroll |
| companion | `local cardsOn = false` in `GirlCompanions` (BETA and map); B toggles; hidden by default |
| proof | `scripts/test/test_card_look_pass2.py` 12 tests OK; card suite 315 OK (skipped=34); UI contract 2 OK; full suite 4542 OK before late lane merges (skipped=1863), 4559 tests after merge; synthetic mockups in `captures/card-look-redesign/`; TEST ONLY, 0 Studio Play frames |

## 23. Pass 10 - plate caps, page feet and odd-data safety (TEST ONLY)

Pass 10 keeps every pass 1 to 9 number and card look pass 2 layout, and adds plate end lines, short-screen filter hide and safe fallbacks for more odd names and ids.

| area | pass 10 decision |
|---|---|
| card face and plates | `Art base` 84 x 1 FRAME_INK at 6, 89, 0.55 transparency; `Rarity end` 1 x 12 FRAME_INK at 89, 92, 0.5; `Rarity start` 1 x 12 FRAME_RIM at 6, 92, 0.55; `Frame left` 1 x 128 FRAME_RIM at 2, 6, 0.7; `Plate top` 8 x 1 TITLE_HIGHLIGHT_INK inside token plate at 3, 2, 0.55 |
| tap page | `Page stat foot` 0.92 x 0.1 FRAME_INK inside stat strip at 0.04, 0.86, 0.55; `Description foot` 0.92 x 0.04 FRAME_RIM inside description box at 0.04, 0.94, 0.6; `Page base` 0.88 x 0.004 FRAME_INK at 0.06, 0.985, 0.55; `Page top` 0.88 x 0.003 FRAME_RIM at 0.06, 0.034, 0.6 |
| billboard and reveal | `Back shadow base` 0.82 x 0.02 neutral stone line inside outer shadow at 0.5, 0.92, 0.82; `cinemaLine` dark text stroke at 0.4 transparency |
| short phone grid | `layoutFilters` sets `filterBar.Visible = scrollY >= 52 + barH + 4` after the scroll height clamp, so the filter bar hides only when the scroll would overlap it |
| safe names and ids | `byId` write skips nil and NaN girl ids; `togglePage` accepts only a boolean and toggles otherwise; card face, tap page heading and reveal cinema fall back to `?` for whitespace-only names and ids; edge and grid slots use safe slot names for whitespace-only ids; reveal chip strips control characters; whitespace-only `EdgeMenu` does not hide cards |
| guard | pass 10 round 20 checks BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true`, pass 10 markers and all 20 round tests |
| proof | pass 10 proof is `docs/CARD-AUDIT-PASS10.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 10 is `docs/CARD-AUDIT-PASS10.md`; it is TEST ONLY, 0 Studio Play frames.

## 24. Pass 11 - wider card depth, binder rule, detail finish and safe ids (TEST ONLY)

Pass 11 keeps every pass 1 to 10 number and card look pass 2 layout, and adds wider Yu-Gi-Oh/Pokemon-style static depth lines, binder mounts, detail panel finish and safe id handling.

| area | pass 11 decision |
|---|---|
| card back and billboard | `Back inset top` neutral stone line inside the card back inset; `Back drop base` quiet stone line at 0.5, 0.94 inside the billboard back drop |
| binder page and mounts | `Binder rule` 1 px quiet stone line at y 51 under the collection hint row; `Mount base` 1 px dark line at the sleeve bottom; `Mount top` neutral highlight at the top of each `Card mount` sleeve |
| detail panel | `Detail top` 1 px neutral stone line at 2, 2; `Detail rule` 1 px dark line under the details header at `DETAIL_HEADER_H - 1`; `Detail foot` 1 px dark line near the bottom edge; `Detail mount` sleeve behind the flipped card matches card position and size in `layoutDetail` |
| detail title and scroll | `openDetail` shows safe `CARD - name` with control cleanup and id fallback or `CARD`; dark `detailTitle` text stroke for contrast; `detailScroll.CanvasPosition = Vector2.zero` on open; rejected target resets `detailTitle.Text = "CARD"` |
| detail and grid safe ids | `openDetail` requires a non-empty string or finite number id and rejects nil, NaN, infinite and table ids; grid tap button attaches only for `girl.met` and a non-nil finite id; `detailGirlId` clears on detail close paths; Escape closes detail first then page on a second press |
| title caps and text fit | `Title start` 1 x 30 neutral stone line at 6, 7 and `Title end` cap balance the title bar; ability sentence uses `TextTruncate.AtEnd` |
| guard | pass 11 round 20 checks BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans only, one `TextScaled = true`, pass 11 markers and all 20 round tests |
| proof | pass 11 proof is `docs/CARD-AUDIT-PASS11.md`; TEST ONLY, 0 Studio Play frames, Studio Play checklist owed on TahaLaptop |

The proof for pass 11 is `docs/CARD-AUDIT-PASS11.md`; it is TEST ONLY, 0 Studio Play frames.
