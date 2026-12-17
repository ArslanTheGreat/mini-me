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

## Pass 3 close-out (TEST ONLY)

- **Status:** pass 3 closed on the repo side. 20 fresh rounds, each a failing test first, a real
  fix, a passing focused test, proof in this file, a `docs/PROOF-LEDGER.md` row with the real
  round commit hash and `TEST ONLY`, a Central-time `FROM: BUCK` `claim holds;` heading in
  `BOARD-BUFFY.md`, a commit, merge of `origin/main` before push, and a push to `main`.
  No reset, no force-push. **0 Studio Play frames**, no save, no publish. `SAVE-LOCK.md` never
  edited. Boofy's 13 read-only files and other lanes' files untouched. R6/C0 only, never
  `Right Shoulder.Transform`, no R15.
- **Round commits:** R1 `02a2a29e`, R2 `e7ffc7ba`, R3 `6bc92853`, R4 `935a0511`, R5 `3627c332`,
  R6 `bb621456`, R7 `8ebde73c`, R8 `f314aa5f`, R9 `65536e27`, R10 `51d0e9db`, R11 `4195a5b5`,
  R12 `8c300130`, R13 `25b18f1f`, R14 `0d8eb1a8`, R15 `cb72e2e3`, R16 `aaa744b9`, R17 `665f1221`,
  R18 `5564ccbc`, R19 `92cdddf5`, R20 `581b9ca6`; close-out commit on top.
- **What pass 3 changed (all static polish, TEST ONLY):**
  - **Billboard / in hand (`GirlCompanions`):** redraw signature covers name, rarity, zone and
    art id; unmet cards reset to base 3.0 x 4.375 scale instead of holding a breathing scale;
    soft dark `Card back` plate behind every floating card (1.04 x 1.03, `#12100E` at 0.35
    transparency, radius 0.08, ZIndex 0).
  - **Collection grid (`GirlCardsClient`):** 1 px `Header rule` at y 20 under each rarity tier
    in `#463E3A` at 0.25 transparency, ZIndex 31; 12 px bottom scroll padding beside the 6 px
    right pad; `gridW` first-draw fallback from `CurrentCamera.ViewportSize.X` minus margins and
    pad (same 290 / 330 / 450 / 538 at 320 / 360 / 480 / 568, so 2 / 3 / 4 / 5 columns even
    before AbsoluteSize settles).
  - **Party edge and reveal (`GirlCardsClient`):** 1 px `Title rule` at y 16 in `#6E675C` at
    0.35 transparency; edge hides when there is no second party card and shows again when
    there is; edge title truncates at end for long names; reveal grow eased with
    `1 - (1 - grow)^2` (still 150 -> 264 px over 0.45 s, 3 s close and skip keys); reveal name
    wraps in a 68 px centred block at y -112 to -44 with a 20 px gap below the chip; chip
    widened to 220 px with end truncation and a 1 px `#6E675C` stone border at 0.25.
  - **Tap page (`CardArt.page`):** full rounded `UICorner` caps on `Bond track` and `Bond fill`;
    static `Page title bevel` gradient `#3A322C` to `#26211D`, rotation 90; thin `FRAME_RIM`
    `Heritage rule` at (0.09, 0.934) size (0.82, 0.004), ZIndex 3, inside the heritage guard.
  - **Token / badge / rarity shine (`CardArt.draw`):** 1 x 4 rank-colour `Rarity notch` at
    (69, 100) 0.55 transparency meeting the sheen; 1 x 8 `FRAME_RIM` `Rank tick` at (69, 94)
    0.4 transparency between rarity word and rank badge; transparent `Plate ring` 10 x 10 at
    (2, 2) inside `Token plate` with a 1 px rank-colour `UIStroke` at 0.65 transparency, Border
    mode. Single `Rarity shine`, one 8 px frame shape, no gold / purple frame / rainbow / halo /
    glow, no tween.
  - **Small-screen and long-name edges:** `statText` returns `L%d %d%%` for levels over 99 while
    keeping the measured full line and compact `LV %d - %d%%` fallback; card `displayName` has
    control characters turned into spaces after the pinned declaration, before measuring and
    drawing; edge title and reveal chip use end truncation; collection grid uses viewport width.
- **Checks:** all 20 pass 3 round tests + all 20 pass 1 and 20 pass 2 round tests + `test_card_plate`,
  `test_card_pictures`, `test_card_look_redesign`, `test_ui_contract`,
  `test_card_ui_rules_captures` -> `Ran 157 tests ... OK (skipped=31)`. BETA and map copies of
  `CardArt.luau`, `GirlCardsClient.luau` and `GirlCompanions.luau` are byte-identical. Pass 3
  round 20 guard checks parity, no `rainbow`/`halo`/`glow` lowercase substrings, no
  `TweenService`/`TweenInfo`, no `UITextSizeConstraint` instance, BuilderSans fonts only, one
  `TextScaled = true` in `CardArt`, and all 20 round tests present. `proof_ledger.py --check`
  clean; mirrored test count synced with `maintain.py --ack-source --write --tests <merged count>`
  and `--check` after merging current `origin/main`. Full discovery run can exceed the cloud VM
  300 s limit; focused card suite and `maintain.py --check` are the gate evidence.
- **Owed Studio Play checklist (TahaLaptop; TEST ONLY until then):**
  1. Open the place in Studio Play on TahaLaptop (R6/C0 only) and check zero console errors.
  2. Billboard in the world: card lifts cleanly off bright sky and dark walls with its soft dark
     back plate; met card breathes gently and unmet card sits at base size; name/rarity/zone/art
     changes redraw without stale art.
  3. Collection at 320 / 360 / 480 / 568 widths: 2 / 3 / 4 / 5 centred columns on first open,
     tier header rules sit cleanly between headers and grids, last row clears the bottom bar,
     scrolling to the end has bottom breathing room.
  4. Party edge: title rule under PARTY; edge hidden with one party member and shown with two or
     three; long title truncates; slots, swap tap and spacing unchanged.
  5. Reveal: smooth ease-out grow 150 -> 264; long names wrap to two lines and stay centred below
     the chip; chip shows long names with end truncation and a thin stone border; 3 s close and
     skip keys still work.
  6. Tap page: rounded bond bar caps, stone bevel on the title bar, thin divider above heritage;
     no pinched or cut text at small sizes.
  7. Card face: rarity notch meets the sheen, rank tick separates rarity word and badge, token
     plate has a quiet rank-colour inner ring; all five rarities still read clearly and nothing
     uses gold / purple frame / rainbow / halo / glow or animation.
  8. Long-name and stat edges: very long names and names with tabs/newlines show clean spaces and
     fit; level 100+ shows the short `L100 100%` stat; run a few small-screen taps and reveals.
  9. Record frames and results before marking any pass 3 round done. Studio Play stays owed on
     TahaLaptop; pass 3 remains TEST ONLY.
