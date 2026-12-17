# CARD-AUDIT-PASS3 - floating cards in the world, grid, edge, reveal and page polish, Pass 3

Pass 3 of the floating-cards lane, starting from current `main` after pass 2 close-out
(`43042e76`, merged through NPC pass 2 `11ccb7ee` and later `08f17a07`).
Master's order of 17 Dec 2026: keep going with pass 3; focus on card look and feel in the world
(billboard, collection grid, party edge, reveal), the tap page, token / badge / rarity shine
polish, small-screen and long-name edge cases, with static polish rules kept. All passes stay
TEST ONLY; Studio Play stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, commits, and pushes to `main`.

## Round 1 - billboard redraw signature covers all card fields

- **Fault / gap:** the floating billboard redrew only on `met` or `bond` changes, so a changed name, rarity, zone or art id stayed stale until the party changed.
- **Fix:** extended the cache signature in `GirlCompanions.refreshCardArt` to include `girl.name`, `girl.rarity`, `girl.zoneName` and `CardArt.artId(girl)` while keeping the single draw path and the same card face.
- **Test:** `scripts/test/test_card_pass3_round01.py` failed first, then passed; pass 1 rounds 13 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - unmet billboard card resets to base scale

- **Fault / gap:** an unmet floating card kept the last breathing scale if it stopped being met, because only met cards wrote `gui.Size`.
- **Fix:** added an `elseif girl then` branch in the render loop that resets `gui.Size` to `CARD_W_SCALE, CARD_H_SCALE`; met cards still breathe and the loop guard stays.
- **Test:** `scripts/test/test_card_pass3_round02.py` failed first, then passed; pass 1 rounds 13 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - floating billboard soft backing plate

- **Fault / gap:** the floating card sat straight on the world with no shadow or backing, so bright skies and dark walls both cut into its stone rim.
- **Fix:** added a `Card back` plate behind the billboard holder: centred, scale 1.04 x 1.03, neutral `Color3.fromRGB(18, 16, 14)` at 0.35 transparency, no border, ZIndex 0, with a soft `UDim.new(0.08, 0)` corner. The card face draw path and scale are unchanged.
- **Test:** `scripts/test/test_card_pass3_round03.py` failed first, then passed; pass 1 rounds 13 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - collection tier header rule

- **Fault / gap:** each rarity tier header sat directly above its card grid with no divider, so headers and cards ran together while scrolling.
- **Fix:** added a 1 px `Header rule` frame at y 20, full grid width, `Color3.fromRGB(70, 62, 58)` at 0.25 transparency, ZIndex 31, between the 18 px header and the grid at y 26. Grid sizes and breakpoints are unchanged.
- **Test:** `scripts/test/test_card_pass3_round04.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - collection scroll bottom padding

- **Fault / gap:** the last card row ended on the scroll edge, so on small phones it sat tight against the bottom bar and looked clipped.
- **Fix:** added `scrollPad.PaddingBottom = UDim.new(0, 12)` beside the existing 6 px right pad. The scroll size, layout filters and CardArt grid are unchanged.
- **Test:** `scripts/test/test_card_pass3_round05.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - party edge title rule

- **Fault / gap:** the PARTY title floated over the edge cards with no divider, unlike the framed card face under it.
- **Fix:** added a 1 px `Title rule` at y 16 across the edge width in neutral stone `Color3.fromRGB(110, 103, 92)` at 0.35 transparency, ZIndex 1. Slots, sizes, swap tap and edge draw are unchanged.
- **Test:** `scripts/test/test_card_pass3_round06.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - party edge hides when there is no second card

- **Fault / gap:** the PARTY edge and its title stayed on screen with only the lead girl in the party, leaving an empty label over the world.
- **Fix:** set initial `edge.Visible = false` and in `drawEdge` set `edge.Visible = #others > 0` before placing slots. Two or three party cards still show, swap tap and edge layout are unchanged.
- **Test:** `scripts/test/test_card_pass3_round07.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - reveal ease-out grow curve

- **Fault / gap:** the reveal card grew linearly and stopped hard at full size, so the entrance felt mechanical.
- **Fix:** after the existing `grow = math.min(1, t / 0.45)` line, eased it with `grow = 1 - (1 - grow) * (1 - grow)` so width, height and backdrop settle smoothly. 150 -> 264 px width, card aspect, 3 s close and skip keys stay.
- **Test:** `scripts/test/test_card_pass3_round08.py` failed first, then passed; pass 1 round 16 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - reveal long-name layout and wider chip

- **Fault / gap:** a long girl name on the reveal card stayed on one 26 px line and clipped off the card edge; the chip also cut off long names badly at 196 px.
- **Fix:** the name label now spans y -112 to -44 (68 px tall, 32 px side inset), wraps at `TextSize = 26` and bottom-aligns centred, keeping a 20 px gap below the chip at -132. The chip widened to 220 px and uses `Enum.TextTruncate.AtEnd`. Reveal timing, keys and card aspect stay.
- **Test:** `scripts/test/test_card_pass3_round09.py` failed first, then passed; pass 1 round 16 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - reveal chip neutral stone border

- **Fault / gap:** the reveal chip was a flat dark pill with a corner but no edge, so on the dark reveal backdrop its outline disappeared.
- **Fix:** added a `UIStroke` on `revealChip` in neutral stone `Color3.fromRGB(110, 103, 92)`, thickness 1, transparency 0.25. Chip size, label, tap and corner stay.
- **Test:** `scripts/test/test_card_pass3_round10.py` failed first, then passed; pass 1 round 16 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - tap page rounded bond bar caps

- **Fault / gap:** the bonded bar on the tap page had square ends, so a partly filled bar looked like a cut-off block inside its track.
- **Fix:** added full `UICorner` radius `UDim.new(1, 0)` to `Bond track` and `Bond fill`. Track/fill positions at 0.86, rank colour, 0.82 width, `Bond line` and the 0.94 heritage position stay.
- **Test:** `scripts/test/test_card_pass3_round11.py` failed first, then passed; pass 2 rounds 8 and 9 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - tap page title bevel gradient

- **Fault / gap:** the tap page title bar was a flat dark strip while the card face title carried a subtle bevel.
- **Fix:** added a static `UIGradient` named `Page title bevel` on `Page title bar`, neutral `Color3.fromRGB(58, 50, 44)` to `Color3.fromRGB(38, 33, 29)`, rotation 90, no tween. Title highlight, name, no TextScaled rule and the single card-face `Title bevel` stay.
- **Test:** `scripts/test/test_card_pass3_round12.py` failed first, then passed; pass 1 round 12 and pass 2 round 9 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - tap page heritage divider rule

- **Fault / gap:** the heritage row sat tight under the bond readout with no separation, so the bottom of the tap page looked cramped.
- **Fix:** inside the existing heritage guard, added a `Heritage rule` frame at scale (0.09, 0.934) size (0.82, 0.004) in `FRAME_RIM`, ZIndex 3, above the 0.94 heritage line. Bond line, heritage text and font stay.
- **Test:** `scripts/test/test_card_pass3_round13.py` failed first, then passed; pass 1 round 12 and pass 2 round 8 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - rarity shine notch

- **Fault / gap:** the rarity sheen was a short bottom-right line with no end cue, so the shine polish stopped abruptly next to the badge.
- **Fix:** added `CardArt.SHINE_NOTCH = { x = 69, y = 100, w = 1, h = 4 }` and a `Rarity notch` frame in `rank.colour` at 0.55 transparency, ZIndex 4, meeting the sheen at y 104 before the badge. Single `Rarity shine`, no gold/purple, no tween, one frame shape and the face layout stay.
- **Test:** `scripts/test/test_card_pass3_round14.py` failed first, then passed; pass 2 round 9 and card plate tests green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - rarity word and rank badge divider tick

- **Fault / gap:** the rarity word ran right up to the rank badge, so the two read as one crowded cluster on the strip.
- **Fix:** added a 1 px `Rank tick` at (69, 94) height 8 in `FRAME_RIM` at 0.4 transparency, ZIndex 4, between `Rarity` word and `Rank` badge. Text sizes, badge box and strip stay.
- **Test:** `scripts/test/test_card_pass3_round15.py` failed first, then passed; pass 2 round 9 and card plate tests green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - token plate inner rank-colour ring

- **Fault / gap:** the token plate had only its stone outer edge, so the rank colour did not tie the token to the card face.
- **Fix:** added a transparent `Plate ring` frame inside `Token plate` at (2, 2) 10 x 10, ZIndex 4, with a 1 px `rank.colour` `UIStroke` at 0.65 transparency in Border mode. Outer plate edge, token shape, colours and size stay.
- **Test:** `scripts/test/test_card_pass3_round16.py` failed first, then passed; pass 2 round 9 and card plate tests green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - three-digit level stat fallback

- **Fault / gap:** a level past 99 kept the compact `LV 100 - 100%` line, which is 12 characters and can clip in the 76 px stat box on a narrow card.
- **Fix:** `statText` now returns `L%d %d%%` for levels over 99 (for example `L100 100%`). The measured full line, the compact `LV %d - %d%%` fallback for levels up to 99 and the single format call stay.
- **Test:** `scripts/test/test_card_pass3_round17.py` failed first, then passed; pass 2 round 7 and pass 1 round 9 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - sanitize control characters in card names

- **Fault / gap:** the face measured a cleaned name inside `getNameSize`, but the visible name label still used the raw `g.name`, so tabs, newlines or other control characters could break the name row.
- **Fix:** after the existing display name declaration, `displayName` is cleaned with `string.gsub(displayName, "%c+", " ")` before both measuring and drawing. The pinned declaration line, two-line fit, font sizes and stroke stay.
- **Test:** `scripts/test/test_card_pass3_round18.py` failed first, then passed; pass 1 round 9 and pass 2 round 7 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - party edge title end truncation

- **Fault / gap:** the party edge title is a single 16 px row; with a long saved display name or large text setting it could draw past the edge width and over its border.
- **Fix:** set `edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd` before parenting. Title size, 12 px BuilderSansBold, colour, y 16 rule, slot layout, swap tap and hide-when-empty stay.
- **Test:** `scripts/test/test_card_pass3_round19.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - collection grid first-draw viewport fallback and pass 3 guard

- **Fault / gap:** on the first collection draw at 568 px, `scroll.AbsoluteSize.X` and `page.AbsoluteSize.X` can both still be 0, so `gridW` fell to 0 and `CardArt.columns` gave the 2-column minimum instead of 5 columns until a later redraw.
- **Fix:** `gridW` now takes a third fallback, `viewportW - HudLayout.MARGIN * 2 - 6`, from `workspace.CurrentCamera.ViewportSize.X` (same effective width as the scroll with its 6 px pad: 290 at 320, 330 at 360, 450 at 480, 538 at 568). Existing scroll/page sizes, `CardArt.columns` guard and 2-column minimum stay.
- **Guard test:** pass 3 static guard checks BETA and map copies byte-identical for all three card files, no `rainbow`/`halo`/`glow` lowercase substrings, no `TweenService`/`TweenInfo`, no `UITextSizeConstraint` instance, BuilderSans fonts only, exactly one `TextScaled = true` in `CardArt`, and all 20 pass 3 round tests present.
- **Test:** `scripts/test/test_card_pass3_round20.py` failed first, then passed; pass 1 rounds 14 and 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.
