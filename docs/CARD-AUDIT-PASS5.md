# CARD-AUDIT-PASS5 - floating cards billboard size, every phone width, rarity clarity and edge cases, Pass 5

Pass 5 of the floating-cards lane, starting from current `main` after pass 4 close-out
(`7e87522a`). Master's order of 17 Dec 2026: keep going with pass 5; focus on the card face and
back at billboard size, how the grid, party edge, reveal and tap page read at every phone width,
rarity and rank clarity, and remaining edge cases with names, bond, level or art. All passes stay
TEST ONLY; Studio Play stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix, runs the
  focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row, posts a
  `FROM: BUCK` `claim holds;` heading in Central time, commits, and pushes to `main`.

## Round 1 - billboard card back soft drop backing

- **Fault / gap:** at billboard size the Card back edge met bright sky and pale stone directly, so the card outline lost shape in daylight.
- **Fix:** added a neutral dark `Back drop` frame behind `Card back`, 1.08 x 1.08 centred, `#0C0A0E` at 0.55 transparency, radius 0.09, ZIndex 0, created before `Card back`. Back size, edge, inset and holder stay.
- **Test:** `scripts/test/test_card_pass5_round01.py` failed first, then passed; pass 3 round 3 and pass 4 rounds 6 and 7 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - unknown rarity word falls back to ROUGH

- **Fault / gap:** the rarity row upper-cased the raw rarity string before the `RANK` fallback, so an unknown rarity showed its raw word next to a grey C rank badge.
- **Fix:** after the pinned `local word = string.upper(rarityKey)`, set `word = "ROUGH"` when `RANK[rarityKey]` is nil. The pinned rarity key, rank fallback and all colour/token logic stay.
- **Test:** `scripts/test/test_card_pass5_round02.py` failed first, then passed; pass 1 round 18 and pass 4 round 16 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - double-letter rank badge size

- **Fault / gap:** the Prism rank is `SS`, two letters at 12 px in a 14 px wide badge, so the second letter could clip at phone scale.
- **Fix:** after `rankBadge.ZIndex = 5`, set `rankBadge.TextSize = 10` when `#rank.rank > 1`. The pinned badge line, font, colour, ZIndex and badge edge stay.
- **Test:** `scripts/test/test_card_pass5_round03.py` failed first, then passed; pass 2 round 5 and pass 4 round 3 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - rank badge text stroke

- **Fault / gap:** the rank letter sat in rank colour on a rank-colour badge with no edge, so pale Rough and Prism badges lost the letter shape on small screens.
- **Fix:** after `badgeEdge.Parent = rankBadge`, added a dark `TITLE_BAR_INK` stroke on `rankBadge` at 0.65 transparency. Badge size, font, colour and edge stay.
- **Test:** `scripts/test/test_card_pass5_round04.py` failed first, then passed; pass 4 round 3 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - non-string card face name

- **Fault / gap:** a table or boolean name became `table: 0x...` on the card face because the field guard used `tostring` as its fallback.
- **Fix:** after the pinned display name cleanup, set `displayName = ""` when `type(g.name) ~= "string"`. The pinned fallback line, control cleanup, name size measurement and layout stay.
- **Test:** `scripts/test/test_card_pass5_round05.py` failed first, then passed; pass 1 round 18 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NOT MET zone label control cleanup

- **Fault / gap:** the zone name on the NOT MET veil was type-guarded but control characters passed raw into the label, so newlines and tabs could break the line.
- **Fix:** after the pinned `local zoneName`, add `zoneName = string.gsub(zoneName, "%c+", " ")`. The pinned guard, veil, tag and Where layout stay.
- **Test:** `scripts/test/test_card_pass5_round06.py` failed first, then passed; pass 1 round 18 and pass 3 round 18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - non-string tap page heading

- **Fault / gap:** the tap page heading cleanup still used `tostring` for non-string names, so a table name showed `table: 0x...` in the title bar.
- **Fix:** after the pinned pass 4 heading cleanup line, add a one-line guard that sets `heading.Text = ""` when `not (type(g.name) == "string")`. The pinned creation and cleanup lines stay.
- **Test:** `scripts/test/test_card_pass5_round07.py` failed first, then passed; pass 4 round 15 and pass 5 round 5 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - tap page ability sentence clean string

- **Fault / gap:** the tap page sentence label took `g.ability` raw, so a table ability could raise on label assignment and control characters could break the wrapped paragraph.
- **Fix:** derive a string-only `sentenceRaw`, turn control runs into spaces in `sentenceText`, and pass `sentenceText` to the sentence label. Box, font, wrapping, alignment and ZIndex stay.
- **Test:** `scripts/test/test_card_pass5_round08.py` failed first, then passed; pass 1 round 12 and pass 4 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - heritage label string guard and cleanup

- **Fault / gap:** a non-string heritage value passed the truthy check and then went into the heritage label, so a table could raise; string heritage with control characters could break the line.
- **Fix:** after the pinned heritage condition, return the finished page early when `type(g.heritage) ~= "string"`, and derive `heritageText` with control runs turned into spaces. The pinned condition, rule and heritage line prefix stay; the label uses `heritageText`.
- **Test:** `scripts/test/test_card_pass5_round09.py` failed first, then passed; pass 1 round 12, pass 2 round 8 and pass 3 round 13 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - tap page facts clean and canonical

- **Fault / gap:** the facts line kept control characters in family, role and rarity, and an unknown rarity showed its raw word while the card badge showed Rough.
- **Fix:** after the pinned facts stroke block, derive string-only `familyText` and `roleText` with control runs turned into spaces, pick canonical `rarityLabel` (`Rough` when the rarity key has no rank), and set `facts.Text` from them. The pinned format line and stroke stay.
- **Test:** `scripts/test/test_card_pass5_round10.py` failed first, then passed; pass 1 round 12 and pass 4 round 14 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - bond fraction helper and card clients

- **Fault / gap:** the party edge and collection grid divided `girl.bond or 0` by 100 directly, so a non-number bond (for example a string or table from bad state) could raise before `CardArt.draw` saw it.
- **Fix:** added `CardArt.bondFraction(value)` with `tonumber`, a NaN and infinity guard, and clamp to 0..1 after divide by 100. GirlCardsClient now passes `CardArt.bondFraction(girl.bond)` in `drawEdge` and `drawPageNow`. Layout and card draw stay.
- **Test:** `scripts/test/test_card_pass5_round11.py` failed first, then passed; pass 2 round 20, pass 3 round 20 and pass 4 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - billboard bond fraction guard

- **Fault / gap:** the billboard card refresh still divided `girl.bond or 0` by 100 directly, so a bad bond from state could raise before `CardArt.draw` ran.
- **Fix:** the billboard refresh passes `bond = CardArt.bondFraction(girl.bond)`. The pinned sig line (which includes raw bond text), redraw gate, holder, offsets and breathing stay.
- **Test:** `scripts/test/test_card_pass5_round12.py` failed first, then passed; pass 3 round 1 and pass 5 round 11 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - reveal name safe cleanup

- **Fault / gap:** the reveal title used `string.upper(girl.name)` directly, so a nil, number or table name could raise or show raw control characters and a table address.
- **Fix:** in `playReveal`, derive a string-only `revealName`, turn control runs into spaces, and upper-case that into `cinemaName.Text`. Reveal timing, card, name box, stroke and hint line stay.
- **Test:** `scripts/test/test_card_pass5_round13.py` failed first, then passed; pass 3 round 9 and pass 4 round 10 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - reveal chip label safe cleanup

- **Fault / gap:** the reveal chip joined `girl.name` straight into a string, so a table name could raise on concat and control characters reached the chip label.
- **Fix:** in `announceCard`, build `chipName` from a string-only name, clean control runs to spaces, fall back to `tostring(girlId)` when empty, then set the chip text. Chip size, position, truncation, corner and stroke stay.
- **Test:** `scripts/test/test_card_pass5_round14.py` failed first, then passed; pass 3 round 9 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - party edge fits short phone height

- **Fault / gap:** the party edge stacked up to three 140 px slots from y 20 with no height check, so on a short or landscape phone the lower slot ran off the screen and could not be tapped.
- **Fix:** after `edge.Visible = #others > 0`, read camera viewport height (fallback 480, NaN guard), compute `fitSlots = math.max(1, math.floor((viewH - 30) / (CardArt.H + 10)))`, and trim extra `others` before the slot loop. The pinned visibility line, slot positions, draw calls and tap buttons stay.
- **Test:** `scripts/test/test_card_pass5_round15.py` failed first, then passed; pass 1 round 15 and pass 3 round 7 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - collection scroll height floor

- **Fault / gap:** the collection scroll size used a fixed bottom inset from full height, so on a short phone the scroll could shrink to almost nothing; a NaN screen width could also pass into filter math.
- **Fix:** guard NaN `screenW` back to 320; read `screenH` from page size or camera viewport (fallback 480, NaN guard), compute `scrollH = math.max(80, screenH - scrollY - 60)`, and set `scroll.Size` from `scrollH`. Filter grid, widths, rows and `scrollY` stay.
- **Test:** `scripts/test/test_card_pass5_round16.py` failed first, then passed; pass 3 round 20 and pass 4 round 8 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - card fit NaN size guard

- **Fault / gap:** on an early frame or a late billboard size, `parent.AbsoluteSize` can be NaN in one axis; `slot.X < 1` is false for NaN, so the UIScale could be set to NaN and the card face could vanish.
- **Fix:** before the pinned small-slot guard in `fit()`, return scale 1 when either slot axis is NaN. The pinned small-slot guard, scale floor and size listener stay.
- **Test:** `scripts/test/test_card_pass5_round17.py` failed first, then passed; pass 3 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - reveal name end truncation

- **Fault / gap:** the reveal name wraps in a fixed 68 px box at 26 px; a very long three-line name had no truncation, so lines could spill outside the box on narrow phones.
- **Fix:** added `cinemaName.TextTruncate = Enum.TextTruncate.AtEnd` after `TextWrapped = true`. Wrapping, stroke, centre alignment, bottom alignment, size, position and timing stay.
- **Test:** `scripts/test/test_card_pass5_round18.py` failed first, then passed; pass 3 round 9 and pass 4 round 10 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - reveal card width clamp for short phones

- **Fault / gap:** the reveal grew to a fixed 264 px wide card (about 385 px tall), so on a short or landscape phone the card was taller than the screen and could sit under the name line.
- **Fix:** keep the pinned grow formula and final size line; add a per-frame `maxWidth` clamp from camera viewport width (`viewW - 40`) and height (`(viewH - 150) * W / H`), with fallbacks 320 x 480 and NaN guards, and clamp `growWidth` before setting the card size. Start width, timing, curve, slot and skip stay.
- **Test:** `scripts/test/test_card_pass5_round19.py` failed first, then passed; pass 1 rounds 16 and 20 and pass 3 round 8 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - camera rebind and pass 5 guard

- **Fault / gap:** the collection filter layout subscribed only to the camera that existed at load. If the camera was nil or was replaced (phone rotation, respawn), filters and scroll kept the old width and never refitted. The lane also had no single guard over pass 5.
- **Fix:** added `boundCamera`, `viewportConn` and `bindCamera()`: on a new camera it disconnects the old viewport signal, connects the new one to `layoutFilters`, and runs `layoutFilters()`; it also listens to `workspace.CurrentCamera` changes. `layoutFilters()` still runs at load. Added `scripts/test/test_card_pass5_round20.py`, which checks this rebind plus BETA/map parity for CardArt, GirlCardsClient and GirlCompanions, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans fonts only, one `TextScaled = true` in CardArt, pass 5 markers (`Back drop`, `bondFraction`, `revealName`, `chipName`, `fitSlots`, `scrollH`, `maxWidth`, `bindCamera`) and all 20 pass 5 round tests.
- **Test:** `scripts/test/test_card_pass5_round20.py` failed first, then passed; pass 3 round 20 and pass 4 round 20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Pass 5 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, a ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `054647c6`, R2 `06fea1a2`, R3 `0be86746`, R4 `dd2bfd04`, R5 `99b35a8d`, R6 `99465fc1`, R7 `b6e3c3aa`, R8 `a3dbd01f`, R9 `d910bbd2`, R10 `bb0009af`, R11 `43725ab1`, R12 `686d10f4`, R13 `708f32bd`, R14 `57853766`, R15 `b33f40b1`, R16 `9036f785`, R17 `824b4db4`, R18 `9edb59e1`, R19 `e1e9cc27`, R20 `596a1c2f`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 5 rows, all hashed, 0 pending, all `TEST ONLY`.
- **What changed:** billboard `Back drop` backing; ROUGH fallback for unknown rarity words; 10 px double-letter rank size and dark rank badge stroke; non-string face name fallback; NOT MET zone control cleanup; non-string tap page heading, sentence and heritage guards plus heritage cleanup; cleaned canonical tap page facts; `CardArt.bondFraction` used by the party edge, grid and billboard; safe cleaned reveal name and chip label; party edge height fit; collection scroll height floor and NaN width guard; card fit NaN size guard; reveal name End truncation; reveal card width clamp for short phones; collection camera rebind and pass 5 guard. No tween, no animated finish, no gold or purple frame, no lowercase banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours.
- **Checks:** all 20 focused `test_card_pass5_roundN` tests failed first then passed; focused card suite 200 tests OK (skipped=31); full discovery count 4179 after merging current main; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save, no publish. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 5, no frames yet)

1. Billboard size: `Back drop` soft dark backing lifts the card off bright sky and pale stone; Card back edge, inset and face bevel read together at distance.
2. Rarity and rank: Rough, Polished, Lustrous, Radiant and Prism cards show the right word, token, badge letter and edge; `SS` fits the badge; an unknown rarity shows ROUGH and a Rough page.
3. Card face edge cases: a bad name shows empty without a table address; control characters in the NOT MET zone label show as spaces; huge level capped at 999; bad art falls back to the drawn plate.
4. Every phone width: collection filters wrap and refit after rotation or camera swap; scroll keeps at least 80 px height; grid cards never overlap; short phones show only the party edge slots that fit and hide the edge when no second card remains.
5. Reveal: long names wrap and truncate inside the name box; the card clamps to short and narrow screens; the chip label and reveal title handle odd names without errors; tap-to-skip works.
6. Tap page: heading, ability sentence, heritage line and facts line show cleaned text for control-character values and safe fallbacks for non-string ability, heritage and unknown rarity.
7. Bond clarity: a bad bond from state shows 0 percent instead of an error in the grid, party edge and billboard.
8. Performance and cleanup: no new tween, no new loop, cards close cleanly, no errors in the output window.
