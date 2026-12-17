# Floating-cards pass 7 - billboard back, frame depth, rank badge, phone fit and bad data (TEST ONLY)

Pass 7 follows pass 6 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - bond fraction bad type guard

- **Fault / gap:** `CardArt.bondFraction` called `tonumber(value)` on any value, and a table or boolean can raise instead of falling to 0.
- **Fix:** added an early `type(value) ~= "string" and type(value) ~= "number"` return 0 before the pinned `tonumber` line, so a bad state bond stays 0 on the face, grid, edge and billboard.
- **Test:** `scripts/test/test_card_pass7_round01.py` failed first, then passed; test_card_pass5_round11, test_card_pass5_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - tap page option type guard

- **Fault / gap:** tap page `opts.count` or `opts.bond` as a table could raise in `tonumber` before the level and bond guards ran.
- **Fix:** copied `opts` with `count` or `bond` set to nil when either is not a string or number, before the pinned `rawCount` and `rawBond` lines.
- **Test:** `scripts/test/test_card_pass7_round02.py` failed first, then passed; test_card_pass2_round08, test_card_pass1_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - draw level and bond safe numbers

- **Fault / gap:** the card face called `tonumber` on `opts.count`, `g.level` and `opts.bond`, so a table level or option could raise before the NaN guards.
- **Fix:** added a `safeNumber(value)` helper that accepts numbers and numeric strings only, and used it for card face `rawCount` and `rawBond`.
- **Test:** `scripts/test/test_card_pass7_round03.py` failed first, then passed; test_card_pass1_round09, test_card_pass2_round08 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - fresh state type guard on both events

- **Fault / gap:** the `Changed` and `Reveal` event handlers stored any truthy `fresh` value into `state`, so a string payload broke party and girl loops.
- **Fix:** both event handlers now replace `state` only when `type(fresh) == "table"`.
- **Test:** `scripts/test/test_card_pass7_round04.py` failed first, then passed; test_card_pass1_round15, test_card_pass5_round20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - companion fresh state type guard

- **Fault / gap:** the companion `changedEvent` handler stored any truthy `fresh` value into `state`, so a string payload broke party key and card rebuild.
- **Fix:** the handler replaces `state` only when `type(fresh) == "table"`.
- **Test:** `scripts/test/test_card_pass7_round05.py` failed first, then passed; test_card_pass3_round01, test_card_pass1_round13 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - companion party list and key guards

- **Fault / gap:** companion rebuild and refresh read `state.party` directly with `ipairs` and `table.concat`, so a nil or non-table party broke card rebuild.
- **Fix:** added `partyList()` (table or empty) and `partyKey()` (stringified key with `tostring` per id), and used them in `rebuildCards` and `refresh` while keeping original id types for lookup.
- **Test:** `scripts/test/test_card_pass7_round06.py` failed first, then passed; test_card_pass3_round01, test_card_pass3_round02 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - companion girl lookup guards bad state

- **Fault / gap:** companion `girlById` looped `state.girls` without a table check and read `g.id` on any element, so bad state could raise.
- **Fix:** `girlById` now uses a table or empty list for `state.girls` and skips non-table rows before comparing `g.id`.
- **Test:** `scripts/test/test_card_pass7_round07.py` failed first, then passed; test_card_pass3_round01, test_card_pass5_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - card client girl lookup guards bad state

- **Fault / gap:** client girlById looped state.girls without a table check and read g.id on any element, so bad state raised in edge, grid and reveal lookup.
- **Fix:** lookup uses a table or empty list for state.girls and skips non-table rows before comparing g.id.
- **Test:** `scripts/test/test_card_pass7_round08.py` failed first, then passed; test_card_pass5_round11, test_card_pass5_round20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - party edge party table guard

- **Fault / gap:** `drawEdge` read `#state.party` and indexed `state.party` directly, so a nil or non-table party raised before the edge could hide.
- **Fix:** `drawEdge` now builds a local `party` table or empty list for the slot loop, and the card tap clone uses the same guard.
- **Test:** `scripts/test/test_card_pass7_round09.py` failed first, then passed; test_card_pass5_round15, test_card_pass6_round07 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - collection grid girls list guard

- **Fault / gap:** `drawPageNow` looped `state.girls` directly and read `g.met` and `g.id` on any element, so a nil list or a non-table row raised on page open.
- **Fix:** built a clean `girls` list from `state.girls` when it is a table, skipped non-table rows, and used that list for byId, met count, tier counts and group builds.
- **Test:** `scripts/test/test_card_pass7_round10.py` failed first, then passed; test_card_pass4_round08, test_card_pass5_round11 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - R rotation party table guard

- **Fault / gap:** the R party rotate key read `#state.party` and cloned it, so a bad party value raised on key press.
- **Fix:** the R key branch now requires `type(state.party) == "table"` and more than one id before cloning and rotating.
- **Test:** `scripts/test/test_card_pass7_round11.py` failed first, then passed; test_card_pass1_round15, test_card_pass5_round20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - filter layout infinite height guard

- **Fault / gap:** `layoutFilters` guarded NaN and under-1 screen height but not infinite height, so `scrollH` could become infinite.
- **Fix:** added a `screenH == math.huge` fallback to 480 right after the pinned height guard, before the scroll height math.
- **Test:** `scripts/test/test_card_pass7_round12.py` failed first, then passed; test_card_pass5_round16, test_card_pass6_round08 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - tiny phone scroll bottom clamp

- **Fault / gap:** when filters wrapped to many rows on a very narrow short phone, `scrollY` went past the screen bottom and the 80 px scroll floor sat below the viewport.
- **Fix:** added a `maxScrollY = math.max(52, screenH - 80 - 60)` clamp; if `scrollY` is larger, clamp it and recompute `scrollH` before setting scroll position and size.
- **Test:** `scripts/test/test_card_pass7_round13.py` failed first, then passed; test_card_pass5_round16, test_card_pass6_round08 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - party edge max fit capped at three

- **Fault / gap:** an infinite or very large viewport height let `maxFit` grow past the three party slots.
- **Fix:** after the pass 6 fit block, `maxFit` is capped at 3 and the party slots are trimmed to the cap again before drawing.
- **Test:** `scripts/test/test_card_pass7_round14.py` failed first, then passed; test_card_pass6_round07, test_card_pass5_round15 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - rank badge solid dark plate

- **Fault / gap:** the rank letter sat on a transparent label with only a thin rank edge, so on the rarity strip it read as a floating letter rather than a badge.
- **Fix:** gave `rankBadge` a `TITLE_BAR_INK` fill at 0 transparency and a `UICorner` of 2 px right after `rankBadge.ZIndex = 5`, keeping the rank colour edge, double-letter size and dark stroke.
- **Test:** `scripts/test/test_card_pass7_round15.py` failed first, then passed; test_card_pass5_round03, test_card_pass5_round04 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - billboard card back rim line

- **Fault / gap:** the billboard card back had a drop edge but no visible inner rim in the narrow margin around the face, so the back read flat at billboard size.
- **Fix:** added `Back rim line` inside `back` at 0.985 x 0.99 scale with a neutral 1 px `Back rim edge` stroke at 0.55 transparency, after `Back edge` and before `Back inset`.
- **Test:** `scripts/test/test_card_pass7_round16.py` failed first, then passed; test_card_pass4_round07, test_card_pass6_round01 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - reveal chip id type guard

- **Fault / gap:** `announceCard` accepted any `girlId`, so a table id could print a table address in the chip and be stored as `pendingGirl`.
- **Fix:** added an early return in `announceCard` when `girlId` is not a string or number, before the girl lookup.
- **Test:** `scripts/test/test_card_pass7_round17.py` failed first, then passed; test_card_pass5_round14, test_card_pass6_round12 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - state fetch table type guards

- **Fault / gap:** server `State` responses were stored with `or state`, so a truthy non-table reply replaced state and broke loops in both clients.
- **Fix:** both card clients now keep the current state unless `StateFn:InvokeServer()` returns a table: client refresh, client boot and companion refresh.
- **Test:** `scripts/test/test_card_pass7_round18.py` failed first, then passed; test_card_pass1_round15, test_card_pass5_round20 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - card tap buttons no auto colour flash

- **Fault / gap:** transparent card tap buttons on the party edge and grid kept default `AutoButtonColor`, so a press could flash the card with the default button tint.
- **Fix:** set `button.AutoButtonColor = false` on both the party edge slot button and the grid card button before parenting.
- **Test:** `scripts/test/test_card_pass7_round19.py` failed first, then passed; test_card_pass1_round15, test_card_pass5_round11 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - grid gap type guard and pass 7 guard

- **Fault / gap:** `CardArt.columns` called `tonumber(gap)` on any value, so a table gap could raise before the pinned gap guard, and pass 7 had no single guard.
- **Fix:** `CardArt.columns` sets `gap = 6` unless gap is a string or number before the pinned `tonumber` line; added `test_card_pass7_round20.py` with this check plus a pass 7 guard over BETA/map parity, no lowercase banned words, no tweens, no `UITextSizeConstraint`, BuilderSans fonts only, one `TextScaled = true`, pass 7 markers and all 20 round tests.
- **Test:** `scripts/test/test_card_pass7_round20.py` failed first, then passed; test_card_pass2_round20, test_card_pass6_round05 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->

## Pass 7 close-out (TEST ONLY)

- **Rounds:** 20 fresh rounds, each a failing focused test first, a real fix, a passing focused test, proof here, one ledger row, a `FROM: BUCK` `claim holds;` heading in Central time, and a commit merged with `origin/main` before push. Commits: R1 `31284531`, R2 `c96bf37a`, R3 `b60477b5`, R4 `44ed860b`, R5 `1e316674`, R6 `d830ddf0`, R7 `69b3b33d`, R8 `eb8ffb81`, R9 `a1828784`, R10 `c8b5a2ec`, R11 `4962969f`, R12 `53898e95`, R13 `ea42d2f2`, R14 `3bbd60ee`, R15 `519c42f5`, R16 `cc336233`, R17 `83c0c405`, R18 `19185dd7`, R19 `9815ddc0`, R20 `66f8ac1f`.
- **Ledger:** `docs/PROOF-LEDGER.md` has 20 unique pass 7 rows, all hashed, 0 pending, all `TEST ONLY`.
- **What changed:** `bondFraction` rejects a non-string, non-number value before `tonumber`; tap page copies `opts` with bad `count` or `bond` set to nil; new `safeNumber` helper guards draw level and bond; client Changed and Reveal events and companion Changed accept only table state; companion `partyList` and `partyKey` tolerate bad party values and `girlById` skips non-table rows; client `girlById`, `drawEdge`, `drawPageNow` and R rotate tolerate bad girls or party; filter layout treats infinite height as 480 and clamps scroll bottom on very narrow short phones; party edge caps fit at three slots; card rank badge gets a solid dark plate with a 2 px corner; billboard card back gets an inner `Back rim line`; reveal chip rejects non-string, non-number ids; State fetch replies replace state only when they are tables; card tap buttons set `AutoButtonColor = false`; `CardArt.columns` guards a bad gap type. No tween, no animated finish, no gold or purple frame, no lowercase banned words, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours.
- **Checks:** all 20 focused `test_card_pass7_roundN` tests failed first then passed; focused card suite 242 tests OK (skipped=31); full discovery count 4270 after merging current main; BETA and map copies byte-identical; `proof_ledger.py --check` clean; `maintain.py --check` clean.
- **Scope:** v794 baseline, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save, no publish. 0 Studio Play frames; no round marked done.

### Studio Play checklist owed on TahaLaptop (pass 7, no frames yet)

1. Billboard against sky and stone: `Back drop edge` and `Back rim line` give the card back depth; card faces still redraw after family, role, crest, style, ability, level or colour changes.
2. Rank clarity: the card rank badge is now a solid dark plate with a small rounded corner under the rank letter and edge, including `SS`; tap page rank badge and bond rim stay.
3. Phone widths: on a very narrow short phone the filter rows do not push the scroll off screen; party edge never shows more than three slots and ends above the bottom edge; grid scroll, filters and reveal chip still read clean on small and tall phones.
4. Tap page: bad `count` or `bond` options show safe level and bond; blank heritage draws no rule; rank badge and facts stay aligned.
5. Bad or odd data: table bond, table level, table options, non-table state replies, non-table event payloads, bad party, bad girls list, table girl id and table grid gap cause no errors; safe text and number helpers keep labels clean.
6. Card press: transparent tap buttons on the party edge and grid do not flash a button tint on press.
7. Reveal: tap, Space and Escape skip; a second reveal does not leave an old heartbeat; chip label never shows a table address.
8. Performance and cleanup: no new tween, no new loop, cards close cleanly, no errors in the output window.
