# Floating-cards pass 9 - sky and stone depth, plate finish, phone edges and odd-data safety (TEST ONLY)

Pass 9 follows pass 8 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - billboard back shadow stone edge

- **Fault / gap:** the billboard outer Back shadow had only a flat translucent fill, so against bright sky or pale stone its outer silhouette dissolved and the card lost the fixed soft edge of the layered back.
- **Fix:** add a static neutral stone UIStroke Back shadow edge 1 px on Back shadow at 0.85 transparency after the corner and before Back drop; Back shadow size, corner, Back drop, Back edge, Back rim line and Back inset stay the same.
- **Test:** `scripts/test/test_card_pass9_round01.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 7-line Back shadow edge stroke present after corner and before Back drop. TEST ONLY, 0 Studio Play frames.

## Round 2 - card face frame base edge hairline

- **Fault / gap:** the Frame base lip sat directly on the bright background with no dark line under it, so at billboard distance the bottom lip looked like a pale strip instead of a deep card edge.
- **Fix:** add a static neutral FRAME_INK hairline Frame base edge 84 x 1 at 6, 137 with 0.5 transparency and ZIndex 2 after Frame base and before Frame side; all existing frame lines stay unchanged.
- **Test:** `scripts/test/test_card_pass9_round02.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Frame base edge present between Frame base and Frame side. TEST ONLY, 0 Studio Play frames.

## Round 3 - card rank badge lower foot

- **Fault / gap:** the rank badge had a quiet top highlight but no lower line, so the 14 x 14 plate looked open at the bottom against the dark rarity strip at small size.
- **Fix:** add a static neutral FRAME_INK line Badge foot 12 x 1 inside rankBadge at 1, 12 with 0.55 transparency and ZIndex 6 after Badge top; rank letter, badge edge and SS TextSize kept.
- **Test:** `scripts/test/test_card_pass9_round03.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Badge foot present between Badge top and the SS size check. TEST ONLY, 0 Studio Play frames.

## Round 4 - tap page rank badge lower foot

- **Fault / gap:** the tap page rank badge had a top highlight only, so on a large page card the bottom of the plate blended into the dark description box edge.
- **Fix:** add a static neutral TITLE_BAR_INK line Page rank foot inside pageRank at 0.08, 0.8 scale width 0.84 height 0.12 with 0.55 transparency and ZIndex 6 after Page rank top and before the description box; page rank edge and letter kept.
- **Test:** `scripts/test/test_card_pass9_round04.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Page rank foot present between Page rank top and the description box. TEST ONLY, 0 Studio Play frames.

## Round 5 - tap page bond fill top highlight

- **Fault / gap:** the tap page bond bar was a flat rank-colour pill, so at a low bond value and on a large page card it read as a plain strip with no depth.
- **Fix:** set bondFill.ClipsDescendants true and add a static neutral TITLE_HIGHLIGHT_INK Bond fill top 1 px line inside bondFill at 0, 0 spanning the fill width with 0.55 transparency and ZIndex 4 after the fill corner and before the bond line; bond track, fill fraction and colours kept.
- **Test:** `scripts/test/test_card_pass9_round05.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line Bond fill top block present between the fill corner and bond line. TEST ONLY, 0 Studio Play frames.

## Round 6 - party edge hides on narrow viewport

- **Fault / gap:** the party edge checked only viewport height, so on a very narrow viewport that cannot hold the 100 px edge card the card still drew off the left edge.
- **Fix:** after the pinned maxFit cap and trim, read viewport width with NaN, below 1 and math.huge guards, then clear the party edge cards when viewW is less than CardArt.W + 4 + HudLayout.MARGIN before the pinned short-height clear; height guards, fitSlots, maxFit and the three-card cap stay the same.
- **Test:** `scripts/test/test_card_pass9_round06.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean viewW guard and narrow clear present after maxFit trim and before the short-height clear. TEST ONLY, 0 Studio Play frames.

## Round 7 - safeRow covers short trim and eye colours

- **Fault / gap:** CardArt.safeRow checked the long colour names and hair, skin and cloth short names, but not the short row fields trim and eye, so a bad short trim or eye colour stayed on the copied row.
- **Fix:** append trim and eye to the safeRow colour field list while keeping the pinned first fields and copy logic; draw and page still copy the row and nil bad colour values.
- **Test:** `scripts/test/test_card_pass9_round07.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean fields list with trim and eye present and the pinned copy tokens kept. TEST ONLY, 0 Studio Play frames.

## Round 8 - tap page heading safe id fallback

- **Fault / gap:** a row with a non-string name cleared the tap page heading even when it had a string or finite numeric id, so the page opened with an empty name.
- **Fix:** after the pinned pass 8 string-name fallback, if heading text is still empty use a safe string or finite numeric id and leave the heading empty only when the id is also unusable; ability and rest of the page kept.
- **Test:** `scripts/test/test_card_pass9_round08.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 6-line heading fallback present after pass 8 block and before abilityParts. TEST ONLY, 0 Studio Play frames.

## Round 9 - reveal cinema name safe id fallback

- **Fault / gap:** when a girl name was blank the reveal cinema name fell back to string.upper(tostring(girl.id)), so a table or bad id printed a raw TABLE: 0x string on the big reveal.
- **Fix:** keep the pinned pass 6 reveal fallback line and add a second check after it: when the cleaned name has no visible text, build a safe string or finite numeric id, clean control characters, clear it when still blank, and set the cinema name; reveal size, skip keys, overlay flag and chip behaviour kept.
- **Test:** `scripts/test/test_card_pass9_round09.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Pinned fallback kept, clean 8-line revealFallback override present before camName, and the pass 6 string.find count still one. TEST ONLY, 0 Studio Play frames.

## Round 10 - announceCard rejects non-finite numeric id

- **Fault / gap:** announceCard accepted any number, so a NaN or infinite numeric girlId set pendingGirl and printed a ready chip for an id that can never match a girl.
- **Fix:** after the pinned type guard and girl lookup, return before pendingGirl for a numeric NaN, math.huge or -math.huge girlId; string ids and finite numbers follow the same chip and reveal path.
- **Test:** `scripts/test/test_card_pass9_round10.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line non-finite numeric guard present after the pinned guard and before pendingGirl. TEST ONLY, 0 Studio Play frames.

## Round 11 - blank string slot id safe names

- **Fault / gap:** pass 8 made table, NaN and infinite ids use ? in slot names but a blank string id still produced Slot  and Card slot  with no visible name.
- **Fix:** after the pinned edge and grid slot.Name lines, if slotId is empty set the name to Slot ? or Card slot ?; all existing id guards, names and layout lines kept.
- **Test:** `scripts/test/test_card_pass9_round11.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 4-line blank slotId name fallback present after pinned edge and grid slot names. TEST ONLY, 0 Studio Play frames.

## Round 12 - clean uploaded art ids at load

- **Fault / gap:** CardArt.ART filled from CardArtIds accepted NaN, infinite, zero, negative and fractional asset values, counted them as painted pictures and only rejected them later in cleanArtId.
- **Fix:** normalize each loaded asset id to a finite positive whole number or 0 before storing and count only nonzero ids; cleanArtId, artId, hasPicture and awaitsPicture stay unchanged.
- **Test:** `scripts/test/test_card_pass9_round12.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean load-time guard present in the IDS loop and no raw tonumber assignment left. TEST ONLY, 0 Studio Play frames.

## Round 13 - tap page facts blank family role fallback

- **Fault / gap:** a row with a table, number or space-only family or role left the tap page facts line as gem and trade labels with empty words beside them.
- **Fix:** keep the pinned facts line and add a fallback after it: replace a family or role with no visible text by ?, and redraw the facts line when either fell back; rarity fallback, text stroke and layout kept.
- **Test:** `scripts/test/test_card_pass9_round13.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 10-line family and role placeholder fallback present after the pinned facts line and before Bond track. TEST ONLY, 0 Studio Play frames.

## Round 14 - card title bar base hairline

- **Fault / gap:** the title bar ended in the pale Title rule with no dark shadow line beneath it, so at a distance the top block blurred into the art window top edge.
- **Fix:** add a static neutral FRAME_INK hairline Title base 84 x 1 at 6, 38 with 0.55 transparency and ZIndex 2 after Title rule and before the art window; title bevel, highlight and rule kept.
- **Test:** `scripts/test/test_card_pass9_round14.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Title base present between Title rule and the art window comment. TEST ONLY, 0 Studio Play frames.

## Round 15 - tap page title base hairline

- **Fault / gap:** the tap page title bar had a top highlight but no lower shadow line before the divider, so at page size the title block ended flat.
- **Fix:** add a static neutral FRAME_INK Page title base line at 0.06, 0.164 scale width 0.88 height 0.004 with 0.55 transparency and ZIndex 2 after Page title highlight and before Page divider; title bevel and heading kept.
- **Test:** `scripts/test/test_card_pass9_round15.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Page title base present between Page title highlight and Page divider. TEST ONLY, 0 Studio Play frames.

## Round 16 - tap page band top cap

- **Fault / gap:** the tap page rank band had a foot at the bottom only, so its top end stopped square against the stone frame.
- **Fix:** add a static Page band cap 0.025 x 0.005 scale rank-colour line at 0.02, 0.04 with 0.4 transparency and ZIndex 3 after Page band and before Page band foot; the long band and foot stay unchanged.
- **Test:** `scripts/test/test_card_pass9_round16.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Page band cap present between Page band and Page band foot. TEST ONLY, 0 Studio Play frames.

## Round 17 - tap page stat strip top highlight

- **Fault / gap:** the tap page stat strip had a rim stroke and no inside highlight, so the gem, trade and rarity words sat in a flat dark plate.
- **Fix:** add a static neutral TITLE_HIGHLIGHT_INK Page stat top line inside statStrip at 0.04, 0.08 scale width 0.92 height 0.1 with 0.5 transparency and ZIndex 2 after the strip edge and before the facts label; strip size, edge and facts kept.
- **Test:** `scripts/test/test_card_pass9_round17.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Page stat top block present inside statStrip before the facts label. TEST ONLY, 0 Studio Play frames.

## Round 18 - not-met veil blank zone fallback

- **Fault / gap:** a row with a table, number or space-only zoneName left the not-met veil Where line blank, so a locked card showed her tag with no place beside it.
- **Fix:** after cleaning control characters from zoneName, replace a name with no visible text by ?; the short string guard, Where line layout and veil opacity stay the same.
- **Test:** `scripts/test/test_card_pass9_round18.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line zoneName placeholder guard present after control clean and before the Where line. TEST ONLY, 0 Studio Play frames.

## Round 19 - reveal chip whitespace id fallback

- **Fault / gap:** a girlId that was a whitespace-only string or a girl with no name left the reveal chip reading New card with blank text, because the pass 8 chip guard ran only when the girl row existed.
- **Fix:** after the pinned pass 8 chip guard, when chipName still has no visible text build a safe id value, use ? when it is also blank, and rewrite the chip label; chip width clamp and visible flag kept.
- **Test:** `scripts/test/test_card_pass9_round19.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 8-line chipId fallback present after pass 8 chip guard and before chipViewW. TEST ONLY, 0 Studio Play frames.

## Round 20 - description box top and pass 9 guard

- **Fault / gap:** the tap page description box had a rim stroke and no inside highlight so its top edge blended into the dark page; pass 9 also had no single guard for parity, polish rules, markers and all round tests.
- **Fix:** add a static neutral TITLE_HIGHLIGHT_INK Description top line inside sentenceBox at 0.04, 0.04 scale width 0.92 height 0.02 with 0.5 transparency and ZIndex 2 after the box edge and before the sentence; add the pass 9 round 20 guard for BETA/map parity, banned words, no tweens, no UITextSizeConstraint, BuilderSans only, one TextScaled, all pass 9 markers and all 20 round tests.
- **Test:** `scripts/test/test_card_pass9_round20.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 3-line Description top block present plus the full pass 9 guard green. TEST ONLY, 0 Studio Play frames.

## Pass 9 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, one ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `18b7ce41`, R2 `19c5b35d`, R3 `73d37e63`, R4 `63ae9a36`, R5 `bff57110`, R6 `c29141a5`, R7 `96f42375`, R8 `14259e6c`, R9 `4226a003`, R10 `2242e639`, R11 `74c56fb9`, R12 `f451db60`, R13 `1aa710a6`, R14 `7a1dcbf2`, R15 `8fb0be78`, R16 `bcd0f5ad`, R17 `aaee08dc`, R18 `4a63abe2`, R19 `cd9ec7d9`, R20 `90ab2191`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 9 rows, all hashed, no pending pass 9 row, all `TEST ONLY`.
- **What changed:** billboard outer shadow gets a neutral stone `Back shadow edge`; card face gets `Frame base edge`, rank badge gets `Badge foot`, tap page rank badge gets `Page rank foot`, bond fill gets `Bond fill top`, card title bar gets `Title base`, tap page title bar gets `Page title base`, page rank band gets `Page band cap`, page stat strip gets `Page stat top` and description box gets `Description top`; party edge hides on a narrow viewport that cannot hold the edge card; `safeRow` also covers short `trim` and `eye` fields; tap page heading falls back to a safe id for non-string names; reveal cinema name and reveal chip use safe id fallbacks and reject non-finite numeric ids; blank string slot ids get `Slot ?` and `Card slot ?` names; uploaded art ids are cleaned at load; blank family, role and zone names fall back to `?`; pass 9 round 20 guard checks parity, static polish rules, markers and all 20 tests.
- **Map test note:** `test_map_pass3_round5` is a map-lane test file, not a card file, and was left untouched. It reads the card-owned `GirlCardsClient`. Its setUp pin `layoutFilters()\n\ntask.spawn` is stale because card pass 5 round 20 added `bindCamera()`, and its scroll size pin `scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 1, -(scrollY + 60))` is stale because card passes 5 to 8 replaced that line with the offset height clamp. The second pin conflicts with the card pass 5 round 16 pin, so it cannot be restored in card source without breaking a card pin. Reported, not edited.
- **Checks:** all 20 focused `test_card_pass9_roundN` tests failed first then passed; focused card suite 256 tests OK (skipped=31); full discovery count 4447 after merging current main; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file edited, no save, no publish. No tween, no animated finish, no gold or purple frame, no banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 9, no frames yet)

1. Billboard against sky and stone: outer `Back shadow edge` plus `Back shadow`, `Back drop`, `Back edge`, `Back rim line` and `Back inset` read as layered depth at distance; cards still turn and trail.
2. Card frame depth: card face `Frame base edge` under `Frame base`; rank badge `Badge foot`; card `Title base`; no flashy colours or animation.
3. Tap page plate finish: `Page rank foot`, `Bond fill top`, `Page title base`, `Page band cap`, `Page stat top`, `Description top`; rank and rarity words stay aligned at page size and on a phone.
4. Party edge on a narrow viewport: edge hides cleanly instead of clipping off the left; on short screens it still hides as in pass 8.
5. Bad rows and odd names: non-string or blank names fall back to safe ids on page heading, reveal cinema and reveal chip; non-finite numeric ids do not open a chip; blank slot ids read `Slot ?` and `Card slot ?`; blank family, role and zone show `?`; bad short colour fields fall back to stone; bad uploaded art ids stay drawn cards.
6. Performance and cleanup: no new tween or loop; cards close cleanly; output window has no errors when a card is met, tapped, swapped, revealed or rotated.
