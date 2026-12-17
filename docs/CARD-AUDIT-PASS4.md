# CARD-AUDIT-PASS4 - floating cards in the world, card back, grid, reveal and page polish, Pass 4

Pass 4 of the floating-cards lane, starting from current `main` after pass 3 close-out
(`04f237d2`). Master's order of 17 Dec 2026: keep going with pass 4; focus on art and frame
depth, rarity and badge clarity, the card back, grid and party edge at every phone width, the
reveal and tap page, and edge cases with names, bond, rank or bad art. All passes stay TEST ONLY;
Studio Play stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, commits, and pushes to `main`.

## Round 1 - card frame static stone bevel gradient

- **Fault / gap:** the stone frame plate was one flat colour, so the card face read thin next to the framed title bar and art window.
- **Fix:** added a static `Frame bevel` `UIGradient` on the face root, neutral `#3E3630` to `#2B2521`, rotation 90, after the corner and before the rim. No tween; plate colour `FRAME`, 2 px rim, one 8 px shape and the face layout stay.
- **Test:** `scripts/test/test_card_pass4_round01.py` failed first, then passed; pass 2 round 9 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - art window top edge line

- **Fault / gap:** the art window had a bottom floor line and an inset hairline, but no top edge, so a bright picture could bleed into the title rule.
- **Fix:** added a static 1 px `Art top` line at the art window top (6, 40, width 84) in `FRAME_RIM` at 0.55 transparency, ZIndex 3, after the art floor. Art window, inset, floor and shape stay.
- **Test:** `scripts/test/test_card_pass4_round02.py` failed first, then passed; pass 2 round 4 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - rank badge stone outline

- **Fault / gap:** the rank badge letter had no edge of its own, so on busy ranks it blended into the rarity strip and sheen.
- **Fix:** added a `Badge edge` `UIStroke` on `rankBadge` in `rank.colour`, thickness 1, 0.55 transparency, Border mode, after the badge ZIndex. Badge box, letter, rank tick and sheen stay.
- **Test:** `scripts/test/test_card_pass4_round03.py` failed first, then passed; pass 2 round 9 and pass 3 round 15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - rarity word dark stroke

- **Fault / gap:** the rarity word was flat rank colour on the dark strip with no edge, so thin letters lost clarity on bright ranks.
- **Fix:** added a dark `TITLE_BAR_INK` stroke on `wordLabel` at 0.7 transparency after its ZIndex. Font, size, colour, rank tick and badge stay.
- **Test:** `scripts/test/test_card_pass4_round04.py` failed first, then passed; pass 3 rounds 15 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - rarity band foot

- **Fault / gap:** the 3 px rank band ran down the left edge and stopped square at the bottom, so the rarity cue ended flat.
- **Fix:** added `CardArt.BAND_FOOT = { x = 6, y = 134, w = 3, h = 1 }` and a `Band foot` frame in `rank.colour` at 0.45 transparency, ZIndex 4, closing the band inside the frame. Band size, shape token, strip and badge stay.
- **Test:** `scripts/test/test_card_pass4_round05.py` failed first, then passed; pass 1 round 7 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - billboard card back stone edge

- **Fault / gap:** the card back plate had only a dark fill, so against bright sky its outline dissolved and the floating card lost its silhouette.
- **Fix:** added a `Back edge` `UIStroke` on the `Card back` frame in neutral stone `Color3.fromRGB(110, 103, 92)`, thickness 1, 0.6 transparency, Border mode, after the corner. Back size, fill, radius and holder stay.
- **Test:** `scripts/test/test_card_pass4_round06.py` failed first, then passed; pass 1 round 13 and pass 3 round 3 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - billboard card back inset hairline

- **Fault / gap:** after the outer edge, the card back was still a plain dark plate with no inner frame, unlike the framed card face in front of it.
- **Fix:** added a transparent `Back inset` frame inside `Card back` at scale 0.9 x 0.92, centred, radius 0.07, ZIndex 0, with a 1 px `Color3.fromRGB(54, 47, 40)` `UIStroke` at 0.5 transparency in Border mode. Outer plate, edge, holder and face stay.
- **Test:** `scripts/test/test_card_pass4_round07.py` failed first, then passed; pass 1 round 13 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - grid width positive floor

- **Fault / gap:** if the scroll, page and camera widths were all zero or negative on an early or odd frame, `gridW` could fall below 1 and rely on the column helper alone.
- **Fix:** added `gridW = math.max(1, gridW)` after the viewport fallback and before `CardArt.columns`. The existing fallback line and `CardArt.columns` guard stay.
- **Test:** `scripts/test/test_card_pass4_round08.py` failed first, then passed; pass 1 rounds 14 and 15 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - party edge title dark stroke

- **Fault / gap:** the PARTY title used light stone text directly over the world, so bright sky or pale stone washed it out.
- **Fix:** added a dark `Color3.fromRGB(20, 17, 15)` stroke on `edgeTitle` at 0.5 transparency, after parenting and before the title rule. Title size, font, colour, truncation, y 16 rule, slots and hide-when-empty stay.
- **Test:** `scripts/test/test_card_pass4_round09.py` failed first, then passed; pass 3 rounds 19 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - reveal name dark stroke

- **Fault / gap:** the reveal name was bright text on the dark backdrop with no edge, so thin letters on long names lost shape.
- **Fix:** added a dark `Color3.fromRGB(8, 6, 10)` stroke on `cinemaName` at 0.35 transparency before the wrapping settings. Name block, 26 px size, centring and timing stay.
- **Test:** `scripts/test/test_card_pass4_round10.py` failed first, then passed; pass 1 round 16 and pass 3 round 9 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - reveal hint line narrow layout

- **Fault / gap:** the reveal hint line used the full screen width with no truncation, so on a 320 px phone the hint could touch the card edges or clip.
- **Fix:** set the hint line to `UDim2.new(1, -32, 0, 20)` (16 px side inset), explicit centre alignment and `Enum.TextTruncate.AtEnd` before its ZIndex. Text, font, colour and position stay.
- **Test:** `scripts/test/test_card_pass4_round11.py` failed first, then passed; pass 3 rounds 9 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - tap page band foot

- **Fault / gap:** the tap page rank band ran the full inner height and stopped square at the bottom, unlike the band foot now on the card face.
- **Fix:** added a `Page band foot` frame at scale (0.02, 0.955) size (0.025, 0.005) in `rank.colour` at 0.4 transparency, ZIndex 3, after the band. Band position, page rim, hairline and layout stay.
- **Test:** `scripts/test/test_card_pass4_round12.py` failed first, then passed; pass 2 round 8 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - tap page title divider

- **Fault / gap:** the tap page title bar and the ability pill sat apart with no divider, so the page read as loose blocks.
- **Fix:** added a `Page divider` frame at scale (0.06, 0.178) size (0.88, 0.004) in `FRAME_RIM` at 0.45 transparency, ZIndex 2, under the title bar and above the pill. Title bevel, highlight, name, pill and layout stay.
- **Test:** `scripts/test/test_card_pass4_round13.py` failed first, then passed; pass 3 rounds 12 and 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - tap page facts stroke

- **Fault / gap:** the facts line on the tap page used flat rank colour on the dark strip, so bright rank words could thin out at small sizes.
- **Fix:** added a `RARITY_BAR_INK` stroke on `facts` at 0.5 transparency after its ZIndex. Facts text, size, font, strip edge and layout stay.
- **Test:** `scripts/test/test_card_pass4_round14.py` failed first, then passed; pass 2 round 8 and pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - tap page heading clean name

- **Fault / gap:** a name with control characters or a non-string value went straight into the page heading label, so odd names could draw boxes or error.
- **Fix:** after the existing heading block, set `heading.Text` from a type-checked name with control runs turned into spaces, and set `Enum.TextTruncate.AtEnd`. The pinned heading creation line stays.
- **Test:** `scripts/test/test_card_pass4_round15.py` failed first, then passed; pass 1 round 12, pass 3 round 18 and pass 4 round 13 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - tap page rarity key guard

- **Fault / gap:** a rarity of `nil`, a number, or NaN was used directly as a table key, so a bad row could error or skip the fallback.
- **Fix:** derived `rarityKey` as `type(g.rarity) == "string" and g.rarity or "Rough"`, then `RANK[rarityKey] or RANK.Rough`, matching the card face guard. Page layout stays.
- **Test:** `scripts/test/test_card_pass4_round16.py` failed first, then passed; pass 1 round 18 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - level cap at 999

- **Fault / gap:** a huge but finite level (for example a corrupted count near 1e12) passed the NaN and infinity guards, then could overflow the stat line width or draw `LV` with a very long number.
- **Fix:** after `local level = math.max(1, math.floor(rawCount))` on both `CardArt.draw` and `CardArt.page`, added `if level > 999 then level = 999 end`. The pinned level line, NaN and infinity guards and short stat form stay.
- **Test:** `scripts/test/test_card_pass4_round17.py` failed first, then passed; pass 1 round 18 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - bad art id guard

- **Fault / gap:** `CardArt.ART[g.id]` indexed the art table with `nil` or a NaN key, which errors in Luau, and accepted non-string/non-number ids.
- **Fix:** inside `CardArt.artId`, read `local id = g.id`, reject `nil`, reject number NaN, infinity and negative infinity, and reject any type other than string or number, returning 0. The pinned `return cleanArtId(CardArt.ART[g.id])` and `cleanArtId` stay.
- **Test:** `scripts/test/test_card_pass4_round18.py` failed first, then passed; pass 1 round 19 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - whitespace-only name floor

- **Fault / gap:** a name of only spaces or tabs is not empty after control cleanup, so `getNameSize` measured blank text through every size instead of returning the floor.
- **Fix:** after the pinned empty-name guard in `getNameSize`, added `if not string.find(safe, "%S") then return CardArt.NAME_MIN end`. Size list, pcall, widest-word check and fallback stay.
- **Test:** `scripts/test/test_card_pass4_round19.py` failed first, then passed; pass 1 round 18 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - clean ability text and pass 4 guard

- **Fault / gap:** `abilityParts` used `tostring(g.ability or "")`, so a non-string ability became `table: 0x...` text and control characters passed into the ability line. The lane had no single guard over its static rules.
- **Fix:** `abilityParts` now takes only a string ability (else empty), turns control runs into spaces, then splits on the first colon as before. Added `scripts/test/test_card_pass4_round20.py`, which checks the clean ability text plus BETA/map parity for CardArt, GirlCardsClient and GirlCompanions, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans fonts only, one `TextScaled = true` in CardArt, all eight pass 4 static element names, and all 20 pass 4 round tests present.
- **Test:** `scripts/test/test_card_pass4_round20.py` failed first, then passed; pass 1 round 8 and pass 2 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 4 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, a ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `8adfda7a`, R2 `42ede2e3`, R3 `fa6ef5f9`, R4 `0f4b5789`, R5 `8e8f8a81`, R6 `917a185a`, R7 `a05ab3fc`, R8 `61cd31b9`, R9 `d9a5d15c`, R10 `c8f53a1c`, R11 `d894ef47`, R12 `30c71269`, R13 `889db693`, R14 `29d2d4a9`, R15 `086607ae`, R16 `7f777729`, R17 `2ff43451`, R18 `8dc4cfcb`, R19 `4590d80f`, R20 `39446cea`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 4 rows, all hashed, 0 pending, all `TEST ONLY`.
- **What changed:** card face static stone bevel, art top line, rank badge edge stroke, rarity word dark stroke, rarity band foot; billboard card back edge and inset hairline; grid width positive floor and party edge title dark stroke; reveal name stroke and narrow hint layout; tap page band foot, title divider, facts stroke, clean name heading, type-checked rarity key; level cap 999 on face and page; bad art id guard; whitespace-only name floor; clean ability text and pass 4 guard. No tween, no animated finish, no gold or purple frame, no lowercase banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours.
- **Checks:** all 20 focused `test_card_pass4_roundN` tests failed first then passed; focused card suite 178 tests OK (skipped=31); full discovery count 4133 after merging current main; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save, no publish. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 4, no frames yet)

1. Card face at 320 px and 375 px: frame bevel, art top line, rank badge edge, rarity word edge, band foot and card back edge/inset read as one stone card in daylight and in shade.
2. Card back on the shoulder billboard: edge and inset hairline stay inside the card at every camera angle and never flicker.
3. Collection grid at 320, 360, 390 and 568 px: at least one column, no zero or negative grid width, cards never overlap and the page scrolls.
4. Party edge at the right side on narrow phones: PARTY title stays legible over bright sky and pale stone, long names truncate, slots fit and the edge hides when empty.
5. Reveal: long names keep their stroke and stay readable, the hint line sits inside 16 px side margins and centres, tap-to-skip still works.
6. Tap page: band foot, title divider, facts stroke, clean heading and rank fallback read correctly for a Rough card, a long name, a control-character name and a non-string ability.
7. Edge cases on device: huge level shows no more than 999, missing or bad art falls back to the drawn plate with no error, whitespace-only name shows the smallest size.
8. Performance and cleanup: no new tween, no new loop, cards close cleanly, no errors in the output window.
