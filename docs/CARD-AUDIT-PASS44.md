# Card audit pass 44 - 20 fresh fail-first guard rounds on the pass 43 card code (TEST ONLY)

Pass 44 follows card audit pass 43 (`08ead204c`, fix/tests `1d886f0e1`) and card redesign 2, all kept untouched. Main was pulled first to `08ead204c`; no pass 44 artifacts existed on origin. Fix/tests commit `2e629addb`; close-out commit follows.

Twenty fresh fail-first rounds target the code pass 43 added: (1) face layout under long names, long stat values and missing or zero stats, (2) detail scroll clamp and scroll flags across window resize and same-card reopen, (3) narrow viewport card limit transitions across 700 px and 1280 px while 1-3 cards show, (4) B toggle and overlays on the same frame and the `HG_TalkOpen` path, (5) collection scroll reset from mid-grid and detail reflow when the visible page reopens after a resize, and (6) server saved() pcall, push state repairs on fresh/broken save tables and the reveal `FireClient` pcall path.

All 20 rounds failed first on clean HEAD `08ead204c`: `Ran 20 tests in 0.010s FAILED (failures=19, errors=1)` (`captures/card-audit-pass44/fail-first.log`). After fixes: `Ran 20 tests in 0.004s OK` (`round-tests.log`). Full card suite: `Ran 1018 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass44/round-01..20/`.

Rules kept: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Card style rules kept: no tween, gold, purple, rainbow, glow or halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled true, companion hides with B, card art untouched. R6 only, no R15, joint C0 only, no Right Shoulder.Transform; no movement, mine, protected `Pickaxe.luau`, `Tools.luau`, `SAVE-LOCK.md` or Boofy read-only files touched. BETA and map copies are byte-identical for all four card files.

## Rounds 01-20

| Round | Topic | Fault and fix |
| --- | --- | --- |
| 01 | Face row finite numbers | `finiteNumber` added; `faceRowsFit` rejects NaN/infinite row fields before bounds. |
| 02 | Face row minimum and names | `FACE_ROW_MIN = 1`; missing/duplicate names and zero-size rows fail `faceRowsFit`. |
| 03 | Face split finite and gap | `finiteRect` added; `faceSplitOk` validates HERO/DATA and requires zero gap. |
| 04 | Stats slack guard | `faceSlackOk` rejects missing/zero stats and needs at least 2 px bottom room. |
| 05 | Detail finite viewport | `finiteViewport` sanitizes NaN/infinite/non-number viewports before `detailMetrics`. |
| 06 | Detail camera resize reflow | `bindDetailViewport` reflows an open detail on camera `ViewportSize` change. |
| 07 | Same-card reopen scroll | `openDetail` resets a NaN/infinite scroll position when reopening the same card. |
| 08 | Detail viewport fields | `detailMetrics` returns sanitized `viewW` and `viewH`. |
| 09 | Slot thresholds 700/1280 | `cardViewportSlots` gives 1 card below 700 px, 2 below 1280 px, else `MAX_CARDS`. |
| 10 | Central visibility helper | `applyCardVisibility` computes show and slot limit together; `redraw` uses it. |
| 11 | RenderStepped restore | Render loop restores a hidden card when the window crosses back over a limit. |
| 12 | B same-frame apply | B toggle calls `applyCardVisibility` before print. |
| 13 | Early talk flag helper | `talkFlagOpen` pcalls and normalizes `HG_TalkOpen` before reveal checks. |
| 14 | EdgeMenu pcall | EdgeMenu attribute read is pcall guarded before legacy shown checks. |
| 15 | Late talk flag path | Late `HG_TalkOpen` path also calls normalized `talkFlagOpen`. |
| 16 | closePage scroll helper | `resetCollectionScroll` resets mid-grid scroll from `closePage` before EdgeMenu clear. |
| 17 | Reopen detail reflow | `reflowVisibleDetail` re-runs `layoutDetail` when visible page reopens. |
| 18 | Server broken save guard | `of(player)` drops non-table values from `pcall(saved, player)`. |
| 19 | Server push clean party | `push` filters party to non-empty strings before `table.concat` attributes. |
| 20 | Server reveal failure log | `addBond` logs `FireClient` pcall failures instead of dropping them silently. |

## Owner Studio Play checks on TahaLaptop

1. Open a met girl's detail at 320 px and at 1920 px; resize the window while the detail stays open and confirm the card and page reflow and vertical scroll still clamps.
2. Reopen the same card after scrolling; confirm the scroll position stays valid and no NaN or jump appears.
3. Narrow the window below 700 px, then between 700 and 1280 px, then past 1280 px with 1-3 party cards; confirm cards hide and come back with room and stay clear of board, portal and HUD.
4. Press B while a talk box or overlay opens or closes on the same frame; confirm the toggle does not leave a card showing over the overlay.
5. Open the collection, scroll to mid-grid, close and reopen; confirm grid scroll resets to top and detail reflows after a resize.
6. Trigger a bond reveal or test hook; confirm no red Output from saved(), push attributes or reveal FireClient.

TEST ONLY. 0 Studio Play frames. No Studio writes, no save, no publish.
