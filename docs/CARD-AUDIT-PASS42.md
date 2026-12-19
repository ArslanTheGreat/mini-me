# Card audit pass 42 - 20 fresh fail-first guard rounds for the floating card and collection (TEST ONLY)

Pass 42 follows card audit pass 41 (`docs/CARD-AUDIT-PASS41.md`), card redesign pass 41 (`docs/CARD-REDESIGN.md`) and card look passes 31-38, all kept untouched. Main was pulled first to `1617c0d9d` (at least the requested floor); no origin work had moved past `1617c0d9d`, so no renumbering was needed. Master's latest card look is the taller 132 x 200 portrait card with her picture on top and name/data at the bottom, closer to her shoulder: lead offset `(4.8, -1.7, 5.8)`, cards 2/3 `(10.2, -1.0, 6.2)` and `(15.2, -1.7, 5.6)`.

Twenty fresh guard rounds were added in the card lane only: `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and the `GirlCards.luau` server. They cover the floating card and collection: card face text fit at 132 x 200 (name, rarity, rank badge and token, divider, ability, stats inside DATA with no overlap or clipping at any text length), detail card at both widths, 1-3 party card placement clear of the FOLLOW THE BEAMS board, Lost Meridian portal, HUD and talk box, show/hide on spawn, reveal, cinema, Deep Well reveal, edge panel and B toggle, collection opening, scrolling and closing, and server card file pcall guards.

Every round failed first: `Ran 20 tests in 0.009s FAILED (failures=24)` across all 20 rounds (`captures/card-audit-pass42/fail-first.log`, copy `fail-first.txt`). After the fixes: `Ran 20 tests in 0.017s OK` (`round-tests.log`). Full card suite: `Ran 978 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass42/round-01..20/` with `checks.log`, `evidence.json` and `report.md`. Fix/tests commit `1f9f5d407`. Twenty `card audit pass 42` TEST ONLY ledger rows.

Rules kept: R6 only, no R15, joint C0 only, no Right Shoulder.Transform, no movement edits, protected `Pickaxe.luau` and `Tools.luau` untouched, `SAVE-LOCK.md` read only and untouched, Boofy's 13 read-only files untouched (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`), no mine files touched, no save and no publish, card art left alone. All rounds are TEST ONLY, 0 Studio Play frames. BETA and map copies are byte-identical for all four card files with `cmp`.

## What changed

- **Card face at 132 x 200:** `DATA` clips its children (`data.ClipsDescendants = true`); `CardArt.heroNameFits` measures at the 13 px floor and switches impossible names to `TextTruncate.AtEnd` while normal names keep the full two-line wrap; `CardArt.HERO_RANK` and `CardArt.HERO_TOKEN` constants drive the rank/token boxes; `CardArt.fitLineSize` shrinks the rarity, ability and stats rows from 12 to 11 to 10 px before truncation. Every face row sits inside DATA with no overlap.
- **Detail card at 320 and 1920:** `detailMetrics` clamps the card to `maxCardW` and exposes `maxScroll`; 320 x 480 gives card 166 x 252, content height 564 and max scroll 144; 1920 x 1080 gives card 243 x 368, content height 733 and max scroll 69. `layoutDetail` uses metrics `maxScroll`; `CardArt` scale fit rejects NaN, infinite or sub-1 UIScale; `detailScroll` is Y-only and enabled; `closePage` clears detail holders and resets detail scroll.
- **Placement and overlays:** `finiteCFrame` rejects bad target or lerp frames in the trail math; `safeShown` wraps overlay checks in pcall; cards hide while `HG_TalkScreen`/`HG_TalkBox` is visible (the talk band overlaps the lead card at 1280 x 720), while 1-3 cards still clear the FOLLOW THE BEAMS board, Lost Meridian portal and top/bottom HUD; newly built cards start `Enabled = false` until the show rule runs; `HG_RevealCardOpen` `"1"` and `"True"` also hide cards; B toggle and existing reveal/cinema/Deep Well/edge rules stay.
- **Collection:** main collection scroll is locked to `ScrollingDirection.Y` and enabled; `openPage` pcalls `HG_closePanels` and `HG_openBag` and sets `EdgeMenu = "CARDS"` before showing the page so floating cards hide on the same frame; `closePage` pcalls the EdgeMenu clear.
- **Server:** `push` rejects bad players, pcalls state lookup and wraps every attribute write in pcall; `state`, `addBond`, `meet` and `setMode` reject nil/bad players with safe return values; State/SetParty/SetMode remote handlers wrap work in pcall and return `failedState` with `ok = false`; Studio BindableFunction hooks are pcall wrapped and return error text instead of throwing. Both BETA and map server copies are byte-identical.

## Rounds 01-20

## Round 01 - DATA clipping and face row bounds

- **Fault / gap:** DATA did not clip children, so long face text could leave the data window.
- **Fix:** Set `data.ClipsDescendants = true`. All seven face rows stay inside 128 x 84 with no overlap.
- **Test:** `scripts/test/test_card_audit_pass42_round01.py` failed first, then passed.
- **Proof:** `captures/card-audit-pass42/round-01/` (TEST ONLY, 0 Studio Play frames).

## Round 02 - Hero name fit fallback

- **Fault / gap:** A name wider than the 84 px hero row even at the 13 px floor still used `TextTruncate.None`.
- **Fix:** Add `CardArt.heroNameFits` measured in pcall at 13 px; switch to `TextTruncate.AtEnd` only when the name cannot fit.
- **Test:** `scripts/test/test_card_audit_pass42_round02.py` failed first, then passed.

## Round 03 - Rank badge and token geometry

- **Fault / gap:** Rank badge and token boxes were hardcoded twice without shared constants.
- **Fix:** Add `CardArt.HERO_RANK = { 98, 4, 20, 20 }` and `CardArt.HERO_TOKEN = { 105, 26, 10, 10 }`; draw sets both position and size from them; rank sits above the token and neither overlaps the name or rarity.
- **Test:** `scripts/test/test_card_audit_pass42_round03.py` failed first, then passed.

## Round 04 - Face line shrink-to-fit

- **Fault / gap:** Rarity, ability and stats used one fixed 12 px size and only truncated on overflow.
- **Fix:** Add `CardArt.fitLineSize` with pcall measurement and 12/11/10 px candidates; apply it to hero rarity (62 px), ability (108 px) and stats (108 px).
- **Test:** `scripts/test/test_card_audit_pass42_round04.py` failed first, then passed.

## Round 05 - Detail metrics at both widths

- **Fault / gap:** `detailMetrics` had no card-width cap guard and did not expose its scroll range.
- **Fix:** Add `maxCardW` clamp and `maxScroll`; 320 x 480 = 166 x 252 card, 564 content height, 144 max scroll; 1920 x 1080 = 243 x 368 card, 733 content height, 69 max scroll.
- **Test:** `scripts/test/test_card_audit_pass42_round05.py` failed first, then passed.

## Round 06 - Layout uses metrics maxScroll

- **Fault / gap:** `layoutDetail` recomputed the scroll limit instead of using the metrics value, and detail scroll was not explicitly enabled.
- **Fix:** Use `m.maxScroll` when valid, set `detailScroll.ScrollingEnabled = true`, keep Y-only direction and X = 0.
- **Test:** `scripts/test/test_card_audit_pass42_round06.py` failed first, then passed.

## Round 07 - Detail card scale fit guard

- **Fault / gap:** `CardArt` UIScale fit accepted its scale result without a finite or sub-1 check.
- **Fix:** Validate `scale.Scale` and fall back to 1; detail card fills 166 x 252 and 243 x 368 at both widths.
- **Test:** `scripts/test/test_card_audit_pass42_round07.py` failed first, then passed.

## Round 08 - closePage clears detail and scroll

- **Fault / gap:** `closePage` hid the detail but left its card/page children and scroll position.
- **Fix:** Clear `detailCard` and `detailPage` children and set `detailScroll.CanvasPosition = Vector2.zero`.
- **Test:** `scripts/test/test_card_audit_pass42_round08.py` failed first, then passed.

## Round 09 - Finite CFrame trail guard

- **Fault / gap:** A NaN or infinite target/lerp CFrame could make a card vanish or jump.
- **Fix:** Add `finiteCFrame` fallback for target and smoothed frames; 1-3 party offsets still clear margins and stay apart.
- **Test:** `scripts/test/test_card_audit_pass42_round09.py` failed first, then passed.

## Round 10 - Talk box hide and placement

- **Fault / gap:** Floating cards could sit over the talk box band, and overlay checks could throw on a malformed GUI.
- **Fix:** Add `safeShown` pcall helper and hide cards while `HG_TalkScreen`/`HG_TalkBox` is visible; 1-3 cards clear board, portal and top/bottom HUD.
- **Test:** `scripts/test/test_card_audit_pass42_round10.py` failed first, then passed.

## Round 11 - Collection scroll axis

- **Fault / gap:** The collection scroll frame had no explicit Y-only direction or enabled pin.
- **Fix:** Set `scroll.ScrollingDirection = Enum.ScrollingDirection.Y` and `scroll.ScrollingEnabled = true` beside the 4 px bar.
- **Test:** `scripts/test/test_card_audit_pass42_round11.py` failed first, then passed.

## Round 12 - openPage hook pcall

- **Fault / gap:** A throwing `HG_closePanels` or `HG_openBag` hook could block the collection from opening.
- **Fix:** Check function type and wrap both calls in pcall before showing the page.
- **Test:** `scripts/test/test_card_audit_pass42_round12.py` failed first, then passed.

## Round 13 - closePage attribute pcall

- **Fault / gap:** Clearing the `EdgeMenu` attribute in `closePage` was unguarded and could throw during close.
- **Fix:** Wrap the CARDS check and clear in pcall, keeping page hide, detail hide and `syncLayer`.
- **Test:** `scripts/test/test_card_audit_pass42_round13.py` failed first, then passed.

## Round 14 - Spawn starts disabled

- **Fault / gap:** A newly built floating card GUI started enabled before the show rule ran.
- **Fix:** Set `gui.Enabled = false` in `makeCard` until `redraw`/B/RenderStepped apply the show rule.
- **Test:** `scripts/test/test_card_audit_pass42_round14.py` failed first, then passed.

## Round 15 - Truthy reveal strings

- **Fault / gap:** `HG_RevealCardOpen` values `"1"` and `"True"` did not hide cards.
- **Fix:** Hide cards for these string truthy values while keeping reveal, cinema, Deep Well and edge rules.
- **Test:** `scripts/test/test_card_audit_pass42_round15.py` failed first, then passed.

## Round 16 - openPage EdgeMenu order

- **Fault / gap:** The page became visible before `EdgeMenu = "CARDS"`, leaving a same-frame gap before floating cards hid.
- **Fix:** Set `EdgeMenu = "CARDS"` before `page.Visible = true`; closePage still clears it.
- **Test:** `scripts/test/test_card_audit_pass42_round16.py` failed first, then passed.

## Round 17 - Server push guard

- **Fault / gap:** `push` called `of(player)` and SetAttribute without a player guard or pcall.
- **Fix:** Reject bad players, pcall `of`, and wrap every SetAttribute through a local `setAttr` pcall helper.
- **Test:** `scripts/test/test_card_audit_pass42_round17.py` failed first, then passed on BETA and map.

## Round 18 - Server public player guards

- **Fault / gap:** `state`, `addBond`, `meet` and `setMode` called `of(player)` before checking the player.
- **Fix:** Reject nil/bad players with safe returns (empty state table, 0, false, `false, "No player."`).
- **Test:** `scripts/test/test_card_audit_pass42_round18.py` failed first, then passed on BETA and map.

## Round 19 - Server remote pcall handlers

- **Fault / gap:** State/SetParty/SetMode remote handlers had no pcall around work or state refresh.
- **Fix:** Wrap each handler in pcall, return `failedState(line)` with `ok = false` on error, and keep `s.ok`/`s.line` on reply.
- **Test:** `scripts/test/test_card_audit_pass42_round19.py` failed first, then passed on BETA and map.

## Round 20 - Server Studio hook pcall

- **Fault / gap:** Studio BindableFunction hooks assigned raw functions, so a throw escaped into Studio.
- **Fix:** Wrap each hook in pcall and return `"error: ..."` text on failure; all six hook names remain.
- **Test:** `scripts/test/test_card_audit_pass42_round20.py` failed first, then passed on BETA and map.

## Close-out

- **Files:** `CardArt.luau` (R01-R04, R07, R18/R19 face/data guards); `GirlCardsClient.luau` (R05-R08, R11-R13, R16); `GirlCompanions.luau` (R09-R10, R14-R15); `GirlCards.luau` server (R17-R20); all four BETA/map copies byte-identical with `cmp`.
- **Tests:** new `scripts/test/card_audit_pass42_pin.py` and `test_card_audit_pass42_round01..20.py` (20 tests). Two old card-lane pins updated for the new guarded bodies: `test_card_audit_pass41_round09.py` (3 detail clears) and `test_card_pass11_round11.py` (2 detail scroll resets). Origin card audit pass 41, card redesign pass 41, card look passes 31-38 and all other card tests stay intact.
- **Proof:** `captures/card-audit-pass42/` with `fail-first.log`, `fail-first.txt`, `round-tests.log`, `card-suite.log`, `proof.md`, and `round-01..20/` (`checks.log`, `evidence.json`, `report.md`).
- **Origin merge:** origin/main moved during close-out to `29bb826c5` (map audit pass 42 close-out, count 8674); merged keeping both sides in `8f940eec3`, origin map pass 42 and NPC pass 43 entries stay intact; final merged tree count mirror 8694.
- **Checks:** failing first `Ran 20 tests in 0.009s FAILED (failures=24)`; focused pass 42 `Ran 20 tests in 0.017s OK`; card suite `Ran 978 tests OK (skipped=34)` on the merged tree; count mirror 8694 (2 OK); board/heading tests 13 OK; `queue_check.py` `QUEUE OK`; `proof_ledger.py --check` clean; `maintain.py --check --tests 8694` consistent; all four `cmp` checks match. Cloud tests only.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md` read only and untouched; Boofy's 13 read-only files untouched; protected `Pickaxe.luau` and `Tools.luau` untouched; R6 only, no R15, joint C0 only, no Right Shoulder.Transform; movement and mine untouched.

## Studio Play checklist owed (Master / TahaLaptop)

Earlier card checklists stay as written in their docs. Pass 42 adds:

- [ ] 107. Card face at 132 x 200: long and normal names, every rarity, rank badges C/B/A/S/SS and tokens, divider, ability and stats all sit inside DATA with no overlap or spill; ordinary names are not cut.
- [ ] 108. Tap a card at 320 px wide and at 1920 px wide: the detail card fills its slot without clipping, the page sits below it, and scrolling is vertical only.
- [ ] 109. 1, 2 and 3 party cards at spawn and near the Lost Meridian portal: no overlap and no cover of the FOLLOW THE BEAMS board, Lost Meridian portal or HUD; when the talk box opens, floating cards hide and return when it closes.
- [ ] 110. On spawn cards start hidden and show once the state arrives; reveal card, cinema, Deep Well reveal, open edge panel, B toggle and collection open/close hide and show them correctly.
- [ ] 111. Collection opens from the bag slot even if another panel close throws; scrolls vertically; closes cleanly and clears detail and scroll.
- [ ] 112. Server card file: no nil/bad-player error in Output; party, mode, bond, meet and state calls return safely; Studio hooks/remotes do not throw.
