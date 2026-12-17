# Floating-cards pass 10 - next plate depth, phone edges and odd-data safety (TEST ONLY)

Pass 10 follows pass 9 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames. `test_map_pass3_round5` is handled outside this lane and is left untouched.

## Round 1 - card art base lip

- **Fault / gap:** the card art window had a floor line and a top highlight but no bottom lip under the picture
- **Fix:** add a 1 px neutral stone Art base line at 6, 89 under the art floor
- **Test:** `scripts/test/test_card_pass10_round01.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt Art base line sits below the art inset and before the rarity strip. TEST ONLY, 0 Studio Play frames.

## Round 2 - rarity end cap

- **Fault / gap:** the rarity plate had a top shine and bottom lip but its right end was open
- **Fix:** add a 1 px neutral stone Rarity end line at 89, 92 inside the rarity strip
- **Test:** `scripts/test/test_card_pass10_round02.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt Rarity end line closes the right end of the rarity plate. TEST ONLY, 0 Studio Play frames.

## Round 3 - frame left depth

- **Fault / gap:** the card frame had a right side and top edge but no left side line, so the frame depth was uneven
- **Fix:** add a 1 px neutral stone Frame left line at 2, 6 down the left side
- **Test:** `scripts/test/test_card_pass10_round03.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt Frame left line balances the existing Frame side line. TEST ONLY, 0 Studio Play frames.

## Round 4 - page stat foot

- **Fault / gap:** the tap page stat strip had a top highlight but no bottom line, so its lower edge blended into the page
- **Fix:** add a 0.92 x 0.1 neutral stone Page stat foot line inside the stats strip at 0.04, 0.86
- **Test:** `scripts/test/test_card_pass10_round04.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt Page stat foot line sits inside the stats strip below the top line and above the facts text. TEST ONLY, 0 Studio Play frames.

## Round 5 - description foot

- **Fault / gap:** the tap page description box had a top highlight but no bottom line, so its lower edge was soft on dark pages
- **Fix:** add a 0.92 x 0.04 neutral stone Description foot line inside the box at 0.04, 0.94
- **Test:** `scripts/test/test_card_pass10_round05.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt Description foot line sits inside the description box below the top line and above the sentence. TEST ONLY, 0 Studio Play frames.

## Round 6 - hide filters on overlap

- **Fault / gap:** on a short screen the scroll area moved up over the family filter bar, so the filter buttons were covered
- **Fix:** hide the filter bar when scrollY is less than its natural bottom, and show it again when there is room
- **Test:** `scripts/test/test_card_pass10_round06.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient layoutFilters hides the filter bar only when the scroll starts above the bar bottom. TEST ONLY, 0 Studio Play frames.

## Round 7 - nil and NaN girl id guard

- **Fault / gap:** drawPageNow wrote every girl id into a lookup table, so a nil id or NaN number id would raise an error and stop the page redraw
- **Fix:** write the lookup entry only when g.id is not nil and not NaN
- **Test:** `scripts/test/test_card_pass10_round07.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient drawPageNow guards the byId write against nil and NaN keys. TEST ONLY, 0 Studio Play frames.

## Round 8 - page heading whitespace fallback

- **Fault / gap:** a page heading built from a whitespace-only name and a whitespace-only string id stayed blank
- **Fix:** after the pass 9 fallback, replace any heading with no visible character by a question mark
- **Test:** `scripts/test/test_card_pass10_round08.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt page heading uses string.match for a final visible-character check and falls back to ?. TEST ONLY, 0 Studio Play frames.

## Round 9 - card face whitespace fallback

- **Fault / gap:** a card face with a whitespace-only name and a whitespace-only string id drew an empty name line
- **Fix:** after the pass 8 numeric fallback, replace any whitespace-only displayName from a string name by a question mark
- **Test:** `scripts/test/test_card_pass10_round09.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt card face uses string.match for a final visible-character check and falls back to ?. TEST ONLY, 0 Studio Play frames.

## Round 10 - cinema name final fallback

- **Fault / gap:** a reveal name built from a whitespace id became empty on the cinema heading
- **Fix:** after the pass 9 reveal fallback, replace an empty cinema name by a question mark
- **Test:** `scripts/test/test_card_pass10_round10.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient playReveal sets ? when the final cinema heading text is empty. TEST ONLY, 0 Studio Play frames.

## Round 11 - toggle page boolean guard

- **Fault / gap:** the public HG_openCards entry assigned its argument straight to page.Visible, so a non-boolean argument could raise a property type error
- **Fix:** assign only boolean arguments to page.Visible and toggle for any other value
- **Test:** `scripts/test/test_card_pass10_round11.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient togglePage accepts only a boolean argument and toggles otherwise. TEST ONLY, 0 Studio Play frames.

## Round 12 - back shadow base line

- **Fault / gap:** the billboard outer shadow had an edge stroke but no lower base line, so its bottom depth read flat against stone
- **Fix:** add a quiet neutral stone Back shadow base line inside the outer shadow at 0.5, 0.92
- **Test:** `scripts/test/test_card_pass10_round12.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCompanions adds a neutral Back shadow base line inside the outer shadow before the back drop. TEST ONLY, 0 Studio Play frames.

## Round 13 - cinema hint stroke

- **Fault / gap:** the reveal hint line had no dark text stroke, so gold letters washed out over a bright scene
- **Fix:** add a quiet dark text stroke to cinemaLine at 0.4 transparency
- **Test:** `scripts/test/test_card_pass10_round13.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient cinemaLine gets a dark BuilderSans hint stroke for bright scenes. TEST ONLY, 0 Studio Play frames.

## Round 14 - token plate top highlight

- **Fault / gap:** the token medallion had a ring and edge but no top highlight on its dark plate
- **Fix:** add an 8 x 1 neutral highlight Plate top inside the token plate above the token
- **Test:** `scripts/test/test_card_pass10_round14.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt adds a Plate top highlight inside the token plate before the token is drawn. TEST ONLY, 0 Studio Play frames.

## Round 15 - page base line

- **Fault / gap:** the tap page had an inner frame stroke but no base line across the bottom of the stone page
- **Fix:** add a 1 px dark Page base line across the lower page above the bottom edge
- **Test:** `scripts/test/test_card_pass10_round15.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt adds a Page base line inside the tap page before the band. TEST ONLY, 0 Studio Play frames.

## Round 16 - rarity start cap

- **Fault / gap:** the rarity plate had a right end cap but its left end stayed open next to the text box
- **Fix:** add a 1 px neutral stone Rarity start line at 6, 92 inside the left end of the rarity strip
- **Test:** `scripts/test/test_card_pass10_round16.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt adds a Rarity start line at the left end of the rarity strip. TEST ONLY, 0 Studio Play frames.

## Round 17 - chip control cleanup

- **Fault / gap:** the reveal chip could keep control characters from a bad string id in its final text
- **Fix:** after the safe id fallback, replace any control characters left in the reveal chip text by spaces
- **Test:** `scripts/test/test_card_pass10_round17.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient announceCard cleans control characters from the final chip text. TEST ONLY, 0 Studio Play frames.

## Round 18 - slot name whitespace guard

- **Fault / gap:** an edge or grid slot built from a whitespace-only string id kept a blank slot name
- **Fix:** after the pass 9 blank check, replace any slotId with no visible character by the safe slot name in both the edge and grid
- **Test:** `scripts/test/test_card_pass10_round18.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCardsClient drawEdge and drawPageNow replace whitespace-only slot ids with safe slot names. TEST ONLY, 0 Studio Play frames.

## Round 19 - edge menu blank guard

- **Fault / gap:** overlayOpen treated a whitespace-only EdgeMenu attribute string as an open edge panel and hid the floating cards
- **Fix:** treat the EdgeMenu attribute as open only when it contains a visible character
- **Test:** `scripts/test/test_card_pass10_round19.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** GirlCompanions overlayOpen uses string.find for a visible character in the EdgeMenu attribute. TEST ONLY, 0 Studio Play frames.

## Round 20 - page top line and pass 10 guard

- **Fault / gap:** the tap page had no quiet inner line above the title bar and pass 10 had no single guard for parity, polish rules, markers and all 20 tests
- **Fix:** add a 0.88 x 0.003 neutral stone Page top line at 0.06, 0.034 and a pass 10 guard in round 20
- **Test:** `scripts/test/test_card_pass10_round20.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** CardArt adds a Page top line and the round 20 guard checks parity, static polish rules, pass 10 markers and all 20 pass 10 tests. TEST ONLY, 0 Studio Play frames.

## Pass 10 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, one ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `b2233dd9`, R2 `f3b49c18`, R3 `d6ca4b69`, R4 `9de2446e`, R5 `f16818ea`, R6 `51c820c8`, R7 `01657dcf`, R8 `4ba06bb0`, R9 `f4bb6264`, R10 `1f5a62ba`, R11 `cb543ca9` (test pin fixed to the comment before togglePage), R12 `0f9a672b`, R13 `3ef0e0dd`, R14 `a0c970bc`, R15 `3d1b3f3d`, R16 `43d27c17`, R17 `479ef85b`, R18 `770131e9`, R19 `bdb94582`, R20 `a0885eb2`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 10 rows, all hashed, no pending pass 10 row, all `TEST ONLY`.
- **What changed:** card face `Art base` line at the bottom of the art window; rarity plate `Rarity start` and `Rarity end` caps; balanced `Frame left` line; `Page stat foot` and `Description foot` lines; tap page `Page base` and `Page top` lines; `Plate top` highlight on the token medallion; billboard `Back shadow base` line and `cinemaLine` dark hint stroke; short-screen filter bar hide when the scroll would overlap it; safe `byId` writes skip nil and NaN ids; safe `togglePage` boolean handling; whitespace-only names and ids fall back to `?` on card face, tap page heading and reveal cinema; blank edge and grid slot names fall back; reveal chip text strips control characters; whitespace-only `EdgeMenu` no longer hides the cards; pass 10 round 20 guard checks parity, static polish rules, markers and all 20 tests.
- **Outside-lane note:** `test_map_pass3_round5` is fixed on current main outside this lane; it now passes 3 tests and was not edited here.
- **Checks:** all 20 focused `test_card_pass10_roundN` tests failed first then passed; focused card suite OK (skipped=31); full discovery count 4576; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check --tests 4562` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file edited, no save, no publish. No tween, no animated finish, no gold or purple frame, no banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 10, no frames yet)

1. Card face depth: `Art base` under the art window, `Rarity start` and `Rarity end` caps on the rarity plate, `Frame left` balance; no flashy colours or animation.
2. Tap page finish: `Page stat foot`, `Description foot`, `Page base`, `Page top` and token `Plate top`; read at phone size and check no text overlap.
3. Billboard against sky and stone: `Back shadow base` and `Back shadow edge` read as quiet depth at distance; cards still turn and trail.
4. Reveal overlay: `cinemaLine` hint text has a dark stroke on a bright scene; chip text with odd ids shows no control characters.
5. Short phone collection page: family filter bar hides when the scroll would cover it and returns when the screen is tall enough; grid still fits at 320 wide.
6. Bad rows, colours, ids and blank names: nil/NaN girl ids do not stop the page redraw; `HG_openCards` ignores non-boolean open values; blank or whitespace names and ids show `?` on card face, page heading and reveal; blank slot names use safe names; whitespace `EdgeMenu` does not hide cards.
7. Performance and cleanup: no new tween or loop; cards close cleanly; output window has no errors on meet, tap, swap, reveal, rotate and narrow resize.
