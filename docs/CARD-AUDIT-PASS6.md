# Floating-cards pass 6 - billboard readability, frame depth, rank clarity, phone widths and edge cases (TEST ONLY)

Pass 6 follows pass 5 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and a ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - billboard back drop edge

- **Fault / gap:** the soft dark `Back drop` had no rim, so its edge was fuzzy against bright sky and pale stone.
- **Fix:** added a neutral `Back drop edge` UIStroke (RGB 110, 103, 92, 1 px, 0.7 transparency) on `backDrop` after its corner and before `Card back`.
- **Test:** `scripts/test/test_card_pass6_round01.py` failed first, then passed; test_card_pass5_round01, test_card_pass4_round07 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - card frame side depth line

- **Fault / gap:** the inner frame read heavy on the left band and flat on the right side, with no matching inner edge line.
- **Fix:** added a static right inner frame line `Frame side` at x 93, y 6, 1 x 128, `FRAME_RIM` at 0.65 transparency, z2, after `Frame foot`.
- **Test:** `scripts/test/test_card_pass6_round02.py` failed first, then passed; test_card_pass2_round03, test_card_pass1_round04 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - tap page rank badge

- **Fault / gap:** the tap page had the rarity word and colour band but no rank letter, unlike the card face.
- **Fix:** added a `Page rank badge` beside the ability pill: dark strip fill, rank colour 1 px edge, corner 4, and centered `rank.rank` text in BuilderSansExtraBold with dark stroke.
- **Test:** `scripts/test/test_card_pass6_round03.py` failed first, then passed; test_card_pass2_round18, test_card_pass1_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - bond track edge on tap page

- **Fault / gap:** the dark bond track sat on a dark page with no rim, so a 0 percent bond bar was hard to see.
- **Fix:** added a `Bond track edge` UIStroke (`FRAME_RIM`, 1 px, 0.4 transparency) on `bondTrack` after its corner.
- **Test:** `scripts/test/test_card_pass6_round04.py` failed first, then passed; test_card_pass2_round08, test_card_pass1_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - safe text helper

- **Fault / gap:** the shared `text()` and `line()` helpers assigned raw values to `TextLabel.Text`; a table or NaN value could raise before page cleanup lines ran.
- **Fix:** added a `safeText(value)` helper (strings, finite numbers, else empty) before `text()`, and changed both `text()` and `line()` to assign `t.Text = safeText(value)`.
- **Test:** `scripts/test/test_card_pass6_round05.py` failed first, then passed; test_card_pass1_round12, test_card_pass1_round18, test_card_pass2_round18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - cloth and trim nil fallbacks

- **Fault / gap:** a row with no cloth or trim colour returned nil from `clothOf` or `trimOf`, so `tint()` arithmetic and art gradients could raise on bad data.
- **Fix:** made `clothOf` fall back to `INK` and `trimOf` fall back to `FRAME_RIM`; real girl colours still win when present.
- **Test:** `scripts/test/test_card_pass6_round06.py` failed first, then passed; test_card_pass1_round12, test_card_pass1_round13 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - party edge fits below the title

- **Fault / gap:** the party edge fit counted only the phone height and not the edge top at y 96 plus its 20 px title gap, so a 480-high phone could draw a third slot past the bottom edge.
- **Fix:** kept the pinned `fitSlots` block and added an `edgeTop = 96 + 20` height cap (`maxFit`) that trims extra slots before the draw loop.
- **Test:** `scripts/test/test_card_pass6_round07.py` failed first, then passed; test_card_pass5_round15, test_card_pass1_round15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - filter layout width floor

- **Fault / gap:** `layoutFilters` guarded NaN width but let 0, negative or infinite width through, so an early camera state could stack all seven filter buttons and push the scroll off a short phone.
- **Fix:** added a `screenW < 1 or screenW == math.huge` guard that falls back to 320 right after the pinned NaN block.
- **Test:** `scripts/test/test_card_pass6_round08.py` failed first, then passed; test_card_pass5_round16, test_card_pass3_round20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - tier header end truncation

- **Fault / gap:** the collection tier header had fixed height and no end truncation, so a long tier label or count could clip hard on a narrow phone.
- **Fix:** set `head.TextTruncate = Enum.TextTruncate.AtEnd` after the header text and before it is parented.
- **Test:** `scripts/test/test_card_pass6_round09.py` failed first, then passed; test_card_pass1_round15, test_card_pass4_round08 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - reveal Escape skip

- **Fault / gap:** the reveal skip accepted tap and Space but not Escape, so a keyboard player had no quick skip key.
- **Fix:** added `or input.KeyCode == Enum.KeyCode.Escape` to the reveal skip condition beside Space.
- **Test:** `scripts/test/test_card_pass6_round10.py` failed first, then passed; test_card_pass4_round11, test_card_pass5_round13 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - reveal blank name fallback

- **Fault / gap:** a girl with a missing or space-only name opened the reveal with an empty title line over the card.
- **Fix:** added a `string.find(revealName, "%S")` check after the pinned upper-case line; if the name has no visible character, `cinemaName.Text` falls back to the upper-cased girl id.
- **Test:** `scripts/test/test_card_pass6_round11.py` failed first, then passed; test_card_pass5_round13, test_card_pass3_round09 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - reveal chip width clamp on narrow phones

- **Fault / gap:** the reveal chip had a fixed 220 px width, so on a phone under 248 px wide its left edge sat off screen.
- **Fix:** in `announceCard`, read camera width with a 320 fallback, guard NaN or under 1, and set `revealChip.Size` to width clamped between 140 and 220 at `viewW - 28`, height 42.
- **Test:** `scripts/test/test_card_pass6_round12.py` failed first, then passed; test_card_pass3_round09, test_card_pass5_round14 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - blank heritage skipped on tap page

- **Fault / gap:** a heritage value made only of spaces passed the non-empty test and drew an empty heritage rule and label.
- **Fix:** after `heritageText` is cleaned, a `string.find(heritageText, "%S")` check returns the page early when no visible character remains.
- **Test:** `scripts/test/test_card_pass6_round13.py` failed first, then passed; test_card_pass5_round09, test_card_pass1_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - card frame top bevel line

- **Fault / gap:** the stone frame had inner lines on the foot and right side but no top bevel line, so the top edge read flat.
- **Fix:** added a static `Frame top` line at x 2, y 2, 92 x 1, `FRAME_RIM` at 0.7 transparency, z2, after `Frame side`.
- **Test:** `scripts/test/test_card_pass6_round14.py` failed first, then passed; test_card_pass6_round02, test_card_pass1_round04 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - reveal name size on narrow phones

- **Fault / gap:** the reveal title stayed at 26 px on every phone, so on narrow screens a long name fit fewer characters before truncation.
- **Fix:** before showing the reveal, read camera width with a 320 fallback and NaN or under-1 guard, then set `cinemaName.TextSize` to 20 under 300 px, 23 under 360 px, else 26 px.
- **Test:** `scripts/test/test_card_pass6_round15.py` failed first, then passed; test_card_pass3_round09, test_card_pass5_round18 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - billboard redraw signature covers art fields

- **Fault / gap:** the billboard redraw signature did not include family, role, crest, style, ability, level or drawn colours, so a change in those fields left the old card face on screen.
- **Fix:** appended `family`, `role`, `crest`, `style`, `ability`, `level` and the colour fields to `sig` after the pinned lines and before the `sig ~= c.sig` check.
- **Test:** `scripts/test/test_card_pass6_round16.py` failed first, then passed; test_card_pass3_round01, test_card_pass5_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - reveal disconnects old heartbeat

- **Fault / gap:** `playReveal` disconnected the old skip connection but not an old `cinemaConn` heartbeat, so starting a second reveal while one was active left an old Heartbeat loop connected.
- **Fix:** before clearing and drawing the reveal card, disconnect and clear `cinemaConn` beside the existing `skipConn` cleanup.
- **Test:** `scripts/test/test_card_pass6_round17.py` failed first, then passed; test_card_pass5_round19, test_card_pass1_round16 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - card fit infinity size guard

- **Fault / gap:** the card fit handled NaN and small slots but an infinite slot size produced an infinite `UIScale`.
- **Fix:** added an infinity guard in `fit()`: if either slot axis equals `math.huge`, set scale 1 and return before the scale math.
- **Test:** `scripts/test/test_card_pass6_round18.py` failed first, then passed; test_card_pass5_round17, test_card_pass1_round04 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - ability colon head whitespace guard

- **Fault / gap:** ability text like "  : Cut" matched a blank head before the colon, so the card face ability line held only spaces.
- **Fix:** the colon split in `abilityParts` now requires `string.find(head, "%S")`; a blank head keeps the full cleaned sentence as the ability name.
- **Test:** `scripts/test/test_card_pass6_round19.py` failed first, then passed; test_card_pass4_round20, test_card_pass1_round08 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - blank face name fallback and pass 6 guard

- **Fault / gap:** a string name of spaces only left the card face name blank, and pass 6 had no single guard test.
- **Fix:** a string name with no visible character now falls back to the string girl id while a non-string name stays empty; added `test_card_pass6_round20.py` with this check plus the pass 6 guard over BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans fonts only, one `TextScaled = true`, pass 6 markers and all 20 round tests.
- **Test:** `scripts/test/test_card_pass6_round20.py` failed first, then passed; test_card_pass5_round05, test_card_pass5_round01 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->

## Pass 6 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, a ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `cf80a246`, R2 `81c916bb`, R3 `20f19627`, R4 `17d9f0a1`, R5 `0be05c92`, R6 `67cf26e9`, R7 `6ed71768`, R8 `b5607b53`, R9 `532b2bcb`, R10 `1bf9d603`, R11 `dc8adfbd`, R12 `57c2338d`, R13 `90df3232`, R14 `30479112`, R15 `cea8e1b0`, R16 `7ac282c0`, R17 `d6b0ce5e`, R18 `398efcd4`, R19 `c9141e9f`, R20 `b7353404`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 6 rows, all hashed, 0 pending, all `TEST ONLY`.
- **What changed:** billboard `Back drop edge` rim for sky and stone contrast; billboard redraw signature covers family, role, crest, style, ability, level and colours; card frame gets static right `Frame side` and top `Frame top` depth lines; tap page gets a bordered `Page rank badge` with rank letter and a `Bond track edge`; shared `safeText` helper protects every label from table, nil and non-finite values; `clothOf` and `trimOf` fall back to stone colours; party edge counts its 96 px top and 20 px title gap before trimming; filter layout falls back to 320 on zero, negative or infinite width; tier headers end-truncate; reveal skips on Escape, falls back to the girl id for a blank name, clamps chip width, steps name size down on narrow phones and disconnects an old heartbeat; blank heritage is skipped; `abilityParts` rejects a blank head before a colon; card fit keeps scale 1 on infinite slot size; blank string face name falls back to the girl id and non-string name stays empty. No tween, no animated finish, no gold or purple frame, no lowercase banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours.
- **Checks:** all 20 focused `test_card_pass6_roundN` tests failed first then passed; focused card suite 221 tests OK (skipped=31); full discovery count 4224 after merging current main; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save, no publish. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 6, no frames yet)

1. Billboard against sky and stone: `Back drop edge` gives the drop a clean rim; card faces redraw after family, role, crest, style, ability, level or colour changes.
2. Frame depth: right inner `Frame side` and top `Frame top` lines read as a quiet bevel with the foot line and left band; no new shape and no glow.
3. Rank clarity: tap page `Page rank badge` shows the same rank letter and colour edge as the card face, including `SS`; empty bond track keeps a visible rim.
4. Bad input: table or NaN labels show empty, not errors; a row with no cloth or trim colour keeps stone colours; a space-only string name shows the girl id while a non-string name stays empty; a blank heritage draws no rule; `  : Cut` ability keeps the full sentence on the face.
5. Small phone: party edge shows only slots that end above the bottom edge; filter bar does not stack to seven rows before the camera is ready; tier headers end-truncate; reveal title steps to 23 or 20 px and the chip clamps its width.
6. Tall phone: grid columns, centred rows, scroll height and reveal vertical placement read clean.
7. Reveal controls: Escape, Space and tap all skip; a second reveal does not leave an old heartbeat; blank name falls back to id; the 3 s auto end still closes.
8. Performance and cleanup: no new tween, no new loop, cards close cleanly, no errors in the output window.
