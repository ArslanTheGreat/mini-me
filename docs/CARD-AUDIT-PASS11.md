# Card look pass 11 - wider card depth, binder mounts, detail view finish and odd-data safety (TEST ONLY)

Pass 11 follows pass 10 and card look pass 2 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames. The Studio Play checklist is owed on TahaLaptop. `test_map_pass3_round5` is outside this lane and left untouched.

## Round 1 - back inset top line

- **Fault / gap:** the floating card back inset had an edge but no top inner line, so the card back read flat against the shadow
- **Fix:** add a quiet neutral stone Back inset top line inside the card back inset
- **Test:** `scripts/test/test_card_pass11_round01.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCompanions adds a Back inset top line inside the back inset before the holder. TEST ONLY, 0 Studio Play frames.

## Round 2 - binder header rule

- **Fault / gap:** the collection binder had a title, count and hint but no rule between the hint row and the filter bar
- **Fix:** add a 1 px quiet stone Binder rule under the hint row at y 51
- **Test:** `scripts/test/test_card_pass11_round02.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Binder rule across the collection page above the filters. TEST ONLY, 0 Studio Play frames.

## Round 3 - mount base line

- **Fault / gap:** the binder card mount had a sleeve edge but no bottom base line, so the sleeve depth read flat
- **Fix:** add a 1 px dark Mount base line at the bottom inside each Card mount sleeve
- **Test:** `scripts/test/test_card_pass11_round03.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Mount base line inside the Card mount before the lead rim check. TEST ONLY, 0 Studio Play frames.

## Round 4 - mount top highlight

- **Fault / gap:** the binder card mount had no top edge highlight, so the sleeve lip did not read under the card
- **Fix:** add a 1 px neutral stone Mount top line inside each Card mount sleeve
- **Test:** `scripts/test/test_card_pass11_round04.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Mount top highlight inside the Card mount before the lead rim check. TEST ONLY, 0 Studio Play frames.

## Round 5 - detail panel top line

- **Fault / gap:** the card detail panel had a rim and inner hairline but no quiet top highlight inside the stone panel
- **Fix:** add a 1 px neutral stone Detail top line inside the detail panel near the top
- **Test:** `scripts/test/test_card_pass11_round05.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Detail top line inside the card detail panel before the title. TEST ONLY, 0 Studio Play frames.

## Round 6 - detail header rule

- **Fault / gap:** the detail panel header had a title and close button with no quiet divider between the header and the body
- **Fix:** add a 1 px dark stone Detail rule under the detail header at DETAIL_HEADER_H - 1
- **Test:** `scripts/test/test_card_pass11_round06.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Detail rule inside the card detail panel under the header title. TEST ONLY, 0 Studio Play frames.

## Round 7 - detail panel foot line

- **Fault / gap:** the card detail panel had no lower inner line, so the scrolling page edge touched the rim with no depth
- **Fix:** add a 1 px dark Detail foot line inside the detail panel near its bottom edge
- **Test:** `scripts/test/test_card_pass11_round07.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Detail foot line inside the card detail panel before the close button. TEST ONLY, 0 Studio Play frames.

## Round 8 - detail card mount sleeve

- **Fault / gap:** the flipped card in the detail view sat bare on the stone panel with no binder sleeve behind it
- **Fix:** add a Detail mount sleeve behind the detail card and match its position and size in layoutDetail
- **Test:** `scripts/test/test_card_pass11_round08.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient adds a Detail mount sleeve behind the detail card and lays it out with the card. TEST ONLY, 0 Studio Play frames.

## Round 9 - escape closes detail first

- **Fault / gap:** Escape closed the detail panel and the binder page together, so one Escape lost the whole collection view
- **Fix:** Escape closes an open detail panel first and keeps the binder page open; a second Escape closes the page
- **Test:** `scripts/test/test_card_pass11_round09.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient Escape handling closes detail before page so one Escape backs out of the card detail. TEST ONLY, 0 Studio Play frames.

## Round 10 - detail title shows safe girl name

- **Fault / gap:** the card detail header always read CARD, so the open detail view did not show whose card it was
- **Fix:** set the detail title to CARD - name with safe name, control cleanup and id fallback, or CARD when blank
- **Test:** `scripts/test/test_card_pass11_round10.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient openDetail sets a safe name in the detail title with fallback. TEST ONLY, 0 Studio Play frames.

## Round 11 - detail scroll reset

- **Fault / gap:** reopening a card detail kept the old scroll position from the last viewed card
- **Fix:** reset detailScroll.CanvasPosition to Vector2.zero each time openDetail shows the detail panel
- **Test:** `scripts/test/test_card_pass11_round11.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient resets the detail scroll to the top when a card detail opens. TEST ONLY, 0 Studio Play frames.

## Round 12 - detail title dark stroke

- **Fault / gap:** the card detail title had no dark text stroke, so thin letters lost contrast over the stone panel
- **Fix:** add a quiet dark text stroke to the detail title
- **Test:** `scripts/test/test_card_pass11_round12.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient detailTitle gets a dark text stroke for contrast on the stone panel. TEST ONLY, 0 Studio Play frames.

## Round 13 - detail id guard

- **Fault / gap:** openDetail accepted a table row with a NaN, infinite or table id instead of rejecting the invalid target
- **Fix:** check the target id is a non-empty string or a finite number before opening the detail view
- **Test:** `scripts/test/test_card_pass11_round13.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient openDetail requires a valid string or finite number id and closes the detail otherwise. TEST ONLY, 0 Studio Play frames.

## Round 14 - description sentence truncate guard

- **Fault / gap:** a very long ability sentence on the tap page could draw below its description box with no end guard
- **Fix:** set sentence.TextTruncate to AtEnd on the ability sentence label
- **Test:** `scripts/test/test_card_pass11_round14.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** CardArt sets TextTruncate AtEnd on the ability sentence so long text stays inside its box. TEST ONLY, 0 Studio Play frames.

## Round 15 - back drop base line

- **Fault / gap:** the billboard back drop had an edge stroke but no lower base line, so its bottom depth stayed soft against bright sky
- **Fix:** add a quiet neutral stone Back drop base line inside the back drop at 0.5, 0.94
- **Test:** `scripts/test/test_card_pass11_round15.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCompanions adds a neutral Back drop base line inside the back drop before the card back. TEST ONLY, 0 Studio Play frames.

## Round 16 - grid tap valid id guard

- **Fault / gap:** a met grid card with a nil, NaN or infinite id still attached a tap button and sent that bad id to the party call
- **Fix:** attach the grid tap button only when girl.met and the girl id is a non-nil finite string or number
- **Test:** `scripts/test/test_card_pass11_round16.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient guards the grid tap button against nil, NaN and infinite ids. TEST ONLY, 0 Studio Play frames.

## Round 17 - detail id cleanup

- **Fault / gap:** closing the card detail left detailGirlId set, so a later refresh could reopen a closed detail panel
- **Fix:** clear detailGirlId on detail tap, detail close, page toggle and Escape close paths while keeping the quiet detail hide block
- **Test:** `scripts/test/test_card_pass11_round17.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient clears detailGirlId when the detail panel closes so refresh does not reopen it. TEST ONLY, 0 Studio Play frames.

## Round 18 - detail title reset on bad open

- **Fault / gap:** a failed detail open hid the view but left the previous girl name in the detail header for the next open
- **Fix:** reset the detail title to CARD when openDetail rejects a bad target
- **Test:** `scripts/test/test_card_pass11_round18.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** GirlCardsClient resets the detail title to CARD on a rejected detail target. TEST ONLY, 0 Studio Play frames.

## Round 19 - title end cap

- **Fault / gap:** the wide card title bar had a left bevel and base rule but its right end was open against the frame
- **Fix:** add a 1 px dark Title end line at the right end of the title bar
- **Test:** `scripts/test/test_card_pass11_round19.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** CardArt adds a Title end cap line at the right end of the wider card title bar. TEST ONLY, 0 Studio Play frames.

## Round 20 - title start line and pass 11 guard

- **Fault / gap:** the card title caps had only a right end line, so the wider title bar had no left start line to match the stone cap rule
- **Fix:** add a 1 px neutral stone Title start line at the left of the title bar and add the pass 11 guard test for parity, static rules, markers and all 20 tests
- **Test:** `scripts/test/test_card_pass11_round20.py` failed first, then passed; focused card suite OK (skipped=39); BETA and map copies identical.
- **Proof:** CardArt adds a Title start line at the title cap left edge; round 20 guard checks parity, static polish rules, pass 11 markers and 20 tests. TEST ONLY, 0 Studio Play frames.

## Pass 11 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, one ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `22f5fba2`, R2 `14e3034a`, R3 `7571584f`, R4 `6f07455c`, R5 `19d909ea`, R6 `e58eff96`, R7 `7e3eacd6`, R8 `8f63e500`, R9 `53f67950`, R10 `e6d56a9c`, R11 `7ce3fd61`, R12 `24f888de`, R13 `b55cef63`, R14 `bbed9c16`, R15 `226a096b`, R16 `5530074e`, R17 `4954cb5e`, R18 `65737a0f`, R19 `7b7b67ad`, R20 `d8cde799`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 11 rows, all hashed, no pending pass 11 row, all `TEST ONLY`.
- **What changed:** card back `Back inset top` line; billboard `Back drop base` line; binder page `Binder rule` under the hint; binder mount `Mount base` and `Mount top`; detail panel `Detail top`, `Detail rule` under the header and `Detail foot`; `Detail mount` sleeve behind the flipped card with layoutDetail position and size; Escape closes detail before page; safe `CARD - name` detail title with id fallback and dark stroke; detail scroll resets to top on open; `openDetail` rejects nil/NaN/infinite/table ids; grid tap button requires a valid finite id; `detailGirlId` clears on detail close paths; detail title resets to `CARD` on rejected target; long description sentence uses `TextTruncate.AtEnd`; `Title end` and `Title start` caps on the title bar; pass 11 round 20 guard checks parity, static polish rules, markers and all 20 tests.
- **Outside-lane note:** `test_map_pass3_round5` is fixed on current main outside this lane; it was not edited here.
- **Checks:** all 20 focused `test_card_pass11_roundN` tests failed first then passed; focused card suite 339 OK (skipped=34); full suite before the final main merge Ran 4598 tests OK (skipped=1871); after merging main at 4633 tests 11 failures and 2 errors only in outside-lane world pass7 round tests (not touched here), and the 2 count mirror tests pass; latest main merge mirrors 4639; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check --tests 4639` clean after mirror sync.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file edited, no save, no publish. No tween, no animated finish, no gold or purple frame, no banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 11, no frames yet)

1. Card back and billboard depth: `Back inset top` on the card back and `Back drop base` inside the back drop read as quiet neutral stone at rest and in turn; no flashy colour or animation.
2. Binder page and mounts: `Binder rule` sits under the hint row; `Mount base` and `Mount top` read inside each `Card mount` sleeve; cream lead rim stays clear; grid still fits at 320 wide.
3. Detail panel: `Detail top`, `Detail rule` under the header and `Detail foot` sit inside the stone panel; `Detail mount` sits behind the flipped card and matches the card at 320 x 568 and 720 x 1024.
4. Detail title and scroll: title reads `CARD - name` with safe id fallback and dark stroke is readable; reopening a card starts the scroll at the top.
5. Detail interactions: Escape closes detail first and a second Escape closes the page; CLOSE, tap outside and detail tap paths clear `detailGirlId` so refresh does not reopen; bad detail target resets the title to `CARD`.
6. Title bars and long text: `Title start` and `Title end` caps align on the wider title bar; a long ability sentence clips at the end inside its description box.
7. Odd data safety and cleanup: nil, NaN, infinite and table ids do not open detail or attach grid tap calls; cards close cleanly; no new tween or loop; Output window has no errors on meet, tap, swap, reveal, rotate and narrow resize.
