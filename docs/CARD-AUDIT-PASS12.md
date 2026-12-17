# Card look pass 12 - wider card finish, reveal and binder details and odd-data safety (TEST ONLY)

Pass 12 follows pass 11 and card look pass 2 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames. The Studio Play checklist is owed on TahaLaptop. `test_map_pass3_round5` is outside this lane and left untouched.

## Round 1 - page facts rule

- **Fault / gap:** the tap page had a stat strip but no quiet rule under the description box before the facts row
- **Fix:** add a 0.82 x 0.003 neutral stone Facts rule at 0.09, 0.735 on the tap page
- **Test:** `scripts/test/test_card_pass12_round01.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Facts rule between the description box and the stat strip. TEST ONLY, 0 Studio Play frames.

## Round 2 - text box top line

- **Fault / gap:** the card text box had a full edge stroke but no quiet top inner line above the ability row
- **Fix:** add a 1 px neutral stone Text box top line inside the card text box at 6, 106
- **Test:** `scripts/test/test_card_pass12_round02.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Text box top line inside the card text box above the text rule. TEST ONLY, 0 Studio Play frames.

## Round 3 - text box base line

- **Fault / gap:** the card text box had no lower inner line, so the stat row touched the bottom edge with no depth
- **Fix:** add a 1 px dark Text box base line inside the card text box at 6, 133
- **Test:** `scripts/test/test_card_pass12_round03.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Text box base line inside the card text box under the stat row. TEST ONLY, 0 Studio Play frames.

## Round 4 - page title start cap

- **Fault / gap:** the tap page title bar had a top highlight and base but no left start cap to match the stone rule
- **Fix:** add a 1 px neutral stone Page title start cap at the left edge of the tap page title bar
- **Test:** `scripts/test/test_card_pass12_round04.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Page title start cap at the left of the tap page title bar. TEST ONLY, 0 Studio Play frames.

## Round 5 - page title end cap

- **Fault / gap:** the tap page title bar had a left start cap but no right end cap to close the stone bar
- **Fix:** add a 1 px dark Page title end cap at the right edge of the tap page title bar
- **Test:** `scripts/test/test_card_pass12_round05.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Page title end cap at the right of the tap page title bar. TEST ONLY, 0 Studio Play frames.

## Round 6 - ability pill top highlight

- **Fault / gap:** the tap page ability pill had an edge stroke but no quiet top highlight on its dark plate
- **Fix:** add a static neutral stone Ability pill top highlight inside the pill
- **Test:** `scripts/test/test_card_pass12_round06.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a static Ability pill top highlight inside the tap page ability pill. TEST ONLY, 0 Studio Play frames.

## Round 7 - bond track top line

- **Fault / gap:** the tap page bond track had an edge stroke but no top highlight line inside its dark rail
- **Fix:** add a 1 px neutral stone Bond track top line inside the bond track
- **Test:** `scripts/test/test_card_pass12_round07.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Bond track top highlight inside the tap page bond track. TEST ONLY, 0 Studio Play frames.

## Round 8 - bond track base line

- **Fault / gap:** the tap page bond track had no lower inner line, so the rail sat flat under the fill
- **Fix:** add a 1 px dark Bond track base line inside the bottom of the bond track
- **Test:** `scripts/test/test_card_pass12_round08.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt adds a Bond track base line inside the bottom of the tap page bond track. TEST ONLY, 0 Studio Play frames.

## Round 9 - page heading dark stroke

- **Fault / gap:** the tap page girl name had no dark text stroke and lost contrast on a bright rank bar
- **Fix:** give the tap page heading a quiet dark text stroke at 0.55 transparency
- **Test:** `scripts/test/test_card_pass12_round09.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt gives the tap page heading a dark stroke for contrast. TEST ONLY, 0 Studio Play frames.

## Round 10 - stat text finite guard

- **Fault / gap:** statText could format a NaN, infinite or out-of-range level or bond percentage from a non-finite caller
- **Fix:** clamp level and bond percentage to finite integers before statText formats the line
- **Test:** `scripts/test/test_card_pass12_round10.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** CardArt statText clamps level and bond percentage to finite integers before formatting. TEST ONLY, 0 Studio Play frames.

## Round 11 - cinema rule

- **Fault / gap:** the reveal cinema name and hint had no quiet stone rule between the card and the hint text
- **Fix:** add a static neutral stone Cinema rule inside the reveal overlay above the hint
- **Test:** `scripts/test/test_card_pass12_round11.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient adds a static Cinema rule above the reveal hint line. TEST ONLY, 0 Studio Play frames.

## Round 12 - reveal chip top highlight

- **Fault / gap:** the reveal corner chip had a stroke but no quiet top highlight on its dark plate
- **Fix:** add a static neutral stone Chip top highlight inside the reveal chip
- **Test:** `scripts/test/test_card_pass12_round12.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient adds a static Chip top highlight inside the reveal chip. TEST ONLY, 0 Studio Play frames.

## Round 13 - filter button top highlight

- **Fault / gap:** the family filter buttons had a stroke and corner but no quiet top highlight on each dark plate
- **Fix:** add a static neutral stone Filter top highlight inside each family filter button
- **Test:** `scripts/test/test_card_pass12_round13.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient adds a static Filter top highlight inside each family filter button. TEST ONLY, 0 Studio Play frames.

## Round 14 - escape detail id clear

- **Fault / gap:** the first Escape closed the detail panel but left detailGirlId set, so a refresh could reopen it
- **Fix:** clear detailGirlId on any Escape key press before the detail-first close branch runs
- **Test:** `scripts/test/test_card_pass12_round14.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient clears detailGirlId on Escape while keeping detail-first close behavior. TEST ONLY, 0 Studio Play frames.

## Round 15 - detail bad row cleanup

- **Fault / gap:** openDetail returned early on a non-table art row without clearing detailGirlId, title or the panel
- **Fix:** clear detailGirlId, reset the title and hide the panel when the resolved row is not a table
- **Test:** `scripts/test/test_card_pass12_round15.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient cleans detail state when openDetail resolves a non-table row. TEST ONLY, 0 Studio Play frames.

## Round 16 - detail refresh valid id

- **Fault / gap:** refreshAllNow reopened the detail panel for any non-nil detailGirlId, including a bad non-finite numeric id
- **Fix:** reopen detail on refresh only when detailGirlId is a string or finite number
- **Test:** `scripts/test/test_card_pass12_round16.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient refreshAllNow checks detailGirlId is a string or finite number before reopening detail. TEST ONLY, 0 Studio Play frames.

## Round 17 - edge tap valid id guard

- **Fault / gap:** an edge card with a bad table or non-finite id could clone the party list and call SetParty with that bad id
- **Fix:** return early from the edge tap callback when the girl id is not a string or finite number
- **Test:** `scripts/test/test_card_pass12_round17.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient edge tap callback ignores a girl id that is not a string or finite number. TEST ONLY, 0 Studio Play frames.

## Round 18 - chip print cleanup

- **Fault / gap:** announceCard printed the raw girl id, so control characters from a bad string id could enter the output log
- **Fix:** clean control characters from the id before the announceCard ready print
- **Test:** `scripts/test/test_card_pass12_round18.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCardsClient cleans control characters from the girl id in the announceCard ready print. TEST ONLY, 0 Studio Play frames.

## Round 19 - back drop top line

- **Fault / gap:** the billboard back drop had a lower base line but no quiet top line, so the top edge stayed soft
- **Fix:** add a quiet neutral stone Back drop top line inside the back drop near its top edge
- **Test:** `scripts/test/test_card_pass12_round19.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCompanions adds a Back drop top line inside the billboard back drop. TEST ONLY, 0 Studio Play frames.

## Round 20 - back inset foot line and pass 12 guard

- **Fault / gap:** the card back inset had a top inner line but no lower inner line, and pass 12 had no single guard for parity, polish rules, markers and all 20 tests
- **Fix:** add a quiet neutral stone Back inset foot line inside the back inset near its bottom edge and add the pass 12 guard
- **Test:** `scripts/test/test_card_pass12_round20.py` failed first, then passed; focused card suite OK (skipped=34); count mirror 2 OK; BETA and map copies identical.
- **Proof:** GirlCompanions adds a Back inset foot line inside the card back inset; round 20 guard checks parity, polish rules, pass 12 markers and 20 tests. TEST ONLY, 0 Studio Play frames.
