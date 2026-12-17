# Floating-cards pass 8 - distance feel, frame depth, plate clarity, short phones and safe edges (TEST ONLY)

Pass 8 follows pass 7 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - billboard outer shadow at distance

- **Fault / gap:** a bright sky or pale stone left only the single drop frame around the floating card, so the back could blend into the background at distance.
- **Fix:** add a neutral outer Back shadow frame at 1.14 x 1.12 behind Back drop with corner 0.1 and 0.72 transparency; back size, edge and inset kept.
- **Test:** `scripts/test/test_card_pass8_round01.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 13-line back shadow block present. TEST ONLY, 0 Studio Play frames.

## Round 2 - card face bottom base lip

- **Fault / gap:** the 2 px rim and inner hairline had no bottom lip, so the lower card edge lost depth against a bright background at billboard size.
- **Fix:** add a neutral Frame base 84 x 1 line at 6, 136 with 0.65 transparency and ZIndex 2 after Frame foot and before Frame side; all pinned frame lines kept.
- **Test:** `scripts/test/test_card_pass8_round02.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Frame base block present. TEST ONLY, 0 Studio Play frames.

## Round 3 - rank badge top highlight

- **Fault / gap:** the solid rank plate read flat and its letter merged with the top edge at a small billboard size.
- **Fix:** add a static neutral Badge top 12 x 1 line inside rankBadge at 1, 1 with 0.35 transparency and ZIndex 6 after the 2 px corner; rank text and edge kept.
- **Test:** `scripts/test/test_card_pass8_round03.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Badge top block present. TEST ONLY, 0 Studio Play frames.

## Round 4 - rarity plate lower lip

- **Fault / gap:** the rarity word plate ended in a dark edge only, so its strip blurred into the text box below at distance.
- **Fix:** add a neutral Rarity lip 84 x 1 line at 6, 103 with 0.6 transparency and ZIndex 4 after Rarity edge and before the text box; rarity strip, shine, sheen and rank badge kept.
- **Test:** `scripts/test/test_card_pass8_round04.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Rarity lip block present. TEST ONLY, 0 Studio Play frames.

## Round 5 - tap page rank badge top highlight

- **Fault / gap:** the tap page rank badge kept a flat plate and its letter blended into the top edge on large page cards.
- **Fix:** add a static neutral Page rank top line inside pageRank at 0.08, 0.08 scale width 0.84 height 0.12 with 0.35 transparency and ZIndex 6 after the rank letter; page rank plate and stroke kept.
- **Test:** `scripts/test/test_card_pass8_round05.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Page rank top block present. TEST ONLY, 0 Studio Play frames.

## Round 6 - very short phone grid scroll clamp

- **Fault / gap:** on screens under 132 px tall the 80 px scroll height floor still pushed the grid bottom past the screen after the pass 7 scroll position clamp.
- **Fix:** add a second scroll height clamp of max(24, screenH - scrollY - 16) after the pinned pass 7 clamp and before scroll position and size; all earlier filter guards kept.
- **Test:** `scripts/test/test_card_pass8_round06.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line minScrollH clamp present after maxScrollY. TEST ONLY, 0 Studio Play frames.

## Round 7 - grid width bad value fallback

- **Fault / gap:** a NaN or infinite scroll or viewport width reached CardArt.columns and could make the grid width guard meaningless on a bad layout reply.
- **Fix:** set gridW to 320 when it is NaN or math.huge after the 1 px floor and before CardArt.columns; cell size and column thresholds kept.
- **Test:** `scripts/test/test_card_pass8_round07.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line gridW guard present before CardArt.columns. TEST ONLY, 0 Studio Play frames.

## Round 8 - party edge hides on very short screens

- **Fault / gap:** when the viewport was shorter than the 116 px edge top plus a 140 px card, one edge slot still drew off the bottom of the screen.
- **Fix:** clear the edge list and hide the edge when viewH is under edgeTop + CardArt.H after the maxFit trim and before the draw loop; fit guards, three-slot cap and slot math kept.
- **Test:** `scripts/test/test_card_pass8_round08.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line short-screen edge hide block present. TEST ONLY, 0 Studio Play frames.

## Round 9 - party edge slot name safe id

- **Fault / gap:** slot.Name joined girl.id directly, so a table id raised on concatenation and a NaN number id printed an odd slot name.
- **Fix:** build slotId from string or finite number ids and use ? for anything else before setting the slot name; party guard, draw, button and swap kept.
- **Test:** `scripts/test/test_card_pass8_round09.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 8-line slotId guard present with no direct name join. TEST ONLY, 0 Studio Play frames.

## Round 10 - grid card slot name safe id

- **Fault / gap:** the collection grid built slot names with a direct girl.id join, so a table id raised and a NaN number id gave an odd slot name.
- **Fix:** build slotId from string or finite number ids and use ? for anything else before setting the grid slot name; grid columns, card draw and button kept.
- **Test:** `scripts/test/test_card_pass8_round10.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 8-line grid slotId guard present with no direct name join. TEST ONLY, 0 Studio Play frames.

## Round 11 - grid card tap party guard

- **Fault / gap:** the grid card tap built the new party by calling ipairs(state.party) directly, so a nil or non-table party raised on tap.
- **Fix:** use a local party table or empty list in the grid tap closure before adding ids; list cap, PartyFn line and refresh kept. Also synced the GirlCompanions map copy and updated four pass 1, pass 3, pass 6 and pass 7 test pins for the remote pass 15 reveal overlay changes so all earlier card tests stay green.
- **Test:** `scripts/test/test_card_pass8_round11.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line grid tap party guard present with no direct state.party loop; old card test pins match remote reveal overlay code. TEST ONLY, 0 Studio Play frames.

## Round 12 - PartyFn reply table guard

- **Fault / gap:** a truthy non-table party reply replaced state on the edge tap, grid tap or R rotate, which broke the next draw or rotate.
- **Fix:** save previous state before each of the three pinned PartyFn lines and restore it unless the reply is a table; pinned PartyFn lines, party checks and refresh calls kept.
- **Test:** `scripts/test/test_card_pass8_round12.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Three 5-line PartyFn table guard blocks present with all three pinned lines kept. TEST ONLY, 0 Studio Play frames.

## Round 13 - client boot log safe state

- **Fault / gap:** the client ready print used #state.girls and table.concat(state.party) directly, so a nil or bad party or girls field raised during boot.
- **Fix:** count girls only from a table and join only string or number party ids before the client ready print; state fetch guard, draw calls and heartbeat kept.
- **Test:** `scripts/test/test_card_pass8_round13.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 9-line boot log guard block present with no direct state fields in the print. TEST ONLY, 0 Studio Play frames.

## Round 14 - bad colour fields safe row copy

- **Fault / gap:** a table or string colour field in a girl row could reach clothOf, trimOf, crest or portrait colour properties and raise in draw or page.
- **Fix:** add CardArt.safeRow to copy a row only when a colour field is not a Color3, nil those bad fields on the copy and call it in draw and page after the table guard; pinned clothOf and trimOf lines kept.
- **Test:** `scripts/test/test_card_pass8_round14.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** SafeRow helper and two draw/page calls present with bad colour fields nilled only on a copy. TEST ONLY, 0 Studio Play frames.

## Round 15 - tap page blank string name fallback

- **Fault / gap:** a string name with only spaces or control characters left the tap page heading blank, while the card face and reveal fell back to the id.
- **Fix:** when g.name is a string and the cleaned heading has no visible text, show the string or finite number id (or empty) on the tap page heading; non-string name handling and all heading pins kept.
- **Test:** `scripts/test/test_card_pass8_round15.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line tap page blank name fallback present before abilityParts. TEST ONLY, 0 Studio Play frames.

## Round 16 - awaitsPicture non-table guard

- **Fault / gap:** awaitsPicture only checked g == nil and then read g.id in the pending list walk, so a string or number girl raised instead of returning false.
- **Fix:** return false for any non-table g before the pinned nil and artId check; pending walk and comment kept.
- **Test:** `scripts/test/test_card_pass8_round16.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line awaitsPicture type guard present before the pending walk. TEST ONLY, 0 Studio Play frames.

## Round 17 - cleanArtId non-number guard

- **Fault / gap:** cleanArtId called tonumber(value) directly, so a table or boolean upload value could raise instead of falling back to 0.
- **Fix:** return 0 for any value that is not a string or number before the pinned tonumber line in cleanArtId; finite whole positive id checks and artId kept. Pass 7 round 1 guard count is scoped to the bondFraction block now that the same type guard appears in cleanArtId.
- **Test:** `scripts/test/test_card_pass8_round17.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line cleanArtId type guard present before tonumber. TEST ONLY, 0 Studio Play frames.

## Round 18 - reveal chip whitespace name fallback

- **Fault / gap:** a string name with only spaces survived the empty-name check and put blank text in the reveal chip instead of her id.
- **Fix:** after the pinned chip text block, replace the label with a safe string or number girlId fallback when the cleaned name has no visible text; chip width clamp and later reveal flags kept.
- **Test:** `scripts/test/test_card_pass8_round18.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line chip whitespace fallback block present before chipViewW. TEST ONLY, 0 Studio Play frames.

## Round 19 - columns bad width type guard

- **Fault / gap:** CardArt.columns called tonumber(width) on any width, so a table or boolean grid width could raise instead of falling back to 2 columns.
- **Fix:** return 2 when width is not a string or number before the pinned tonumber and width guards; gap guard, thresholds and final minimum kept.
- **Test:** `scripts/test/test_card_pass8_round19.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line columns width guard present before tonumber. TEST ONLY, 0 Studio Play frames.

## Round 20 - numeric face name fallback and pass 8 guard

- **Fault / gap:** a blank string name with a numeric girl id still left the card face name empty, because the pass 6 fallback allowed only a string id; pass 8 had no single guard.
- **Fix:** allow a finite number id to fill the blank string name on the card face after the pinned pass 6 fallback; add the pass 8 guard for parity, banned words, no tweens, no UITextSizeConstraint, BuilderSans only, one TextScaled, pass 8 markers and all 20 round tests.
- **Test:** `scripts/test/test_card_pass8_round20.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Numeric face fallback block present plus full pass 8 guard green. TEST ONLY, 0 Studio Play frames.
