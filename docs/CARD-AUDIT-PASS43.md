# Card audit pass 43 - 20 fresh fail-first guard rounds for the floating card, detail, collection and server (TEST ONLY)

Pass 43 redoes the audit lost at 21:14 CST on current main `71de6f4ff`; nothing from the lost pass had landed. It follows card audit pass 42 (`2b9f3a063`), card redesign 2 (`e60d7cbd1`) and NPC pass 37, all kept untouched. Main was pulled first to `71de6f4ff`; no pass 43 artifacts existed on origin. Fix/tests commit `1d886f0e1`; close-out commit follows.

Twenty fresh guard rounds were added in the card lane only: `CardArt.luau`, `GirlCardsClient.luau`, `GirlCompanions.luau` and the `GirlCards.luau` server. They cover (1) card face text fit inside the 132 x 200 face with the top-half image and bottom-half name/data, (2) detail layout and scroll at 320 and 1920, (3) 1-3 party card placement clear of the board, portal and HUD, (4) hide/show with B and during talk boxes and overlays, (5) collection page scroll and open/close, and (6) server-side errors and pcall guards.

All 20 rounds failed first on clean HEAD `71de6f4ff`: `Ran 20 tests in 0.008s FAILED (failures=18, errors=2)` (`captures/card-audit-pass43/fail-first.log`). After the fixes: `Ran 20 tests in 0.004s OK` (`round-tests.log`). Full card suite: `Ran 998 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass43/round-01..20/` with `checks.log`, `evidence.json` and `report.md`.

Rules kept: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Card style rules kept: no tween, gold, purple, rainbow, glow or halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled true, companion hides with B, card art untouched. R6 only, no R15, joint C0 only, no Right Shoulder.Transform; no movement edits; protected `Pickaxe.luau`, `Tools.luau`, `SAVE-LOCK.md`, Boofy's 13 read-only files and mine/mouth/seams/payout untouched. BETA and map copies are byte-identical (`cmp`) for all four card files.

## Rounds 01-20

| Round | Topic | Fault and fix |
| --- | --- | --- |
| 01 | Face rows inside DATA | `CardArt.FACE_ROWS` table added for all seven face rows; geometry test proves each row fits 128 x 84 DATA and none overlap. |
| 02 | `faceRowsFit` guard | Added `CardArt.faceRowsFit()` runtime bound and pairwise overlap check. |
| 03 | Face split | Added `CardArt.faceSplitOk()` proving HERO 2,2,128,112 sits directly above DATA 2,114,128,84 with equal x/w and taller image half. |
| 04 | Stats bottom slack | Added `CardArt.HERO_STATS` (10,69,108,13) and `CardArt.faceBottomSlack()` keeping 2 px below the stats row. |
| 05 | Detail card origin | `detailMetrics` returns `cardX` and `cardY`; test verifies centered card inside inner width at 320 and 1920. |
| 06 | Detail scroll clamp | Added `clampDetailScroll(value, maxScroll)` rejecting NaN/inf and clamping; `layoutDetail` uses it. |
| 07 | Detail widths | `detailMetrics` returns `maxCardW`; test verifies 166 x 252 at 320 and 243 x 368 at 1920 plus caps at 720/1024/2560. |
| 08 | Detail scroll flags | `layoutDetail` reasserts `ScrollingDirection.Y` and `ScrollingEnabled = true` on every layout. |
| 09 | Narrow card limit | `cardViewportLimit` returns 1 below 700 px, 2 below 1100 px, else `MAX_CARDS`; `redraw` enforces it. |
| 10 | Reveal pcall | `safeReveal` pcalls the three reveal checks before legacy `shown` calls so a malformed GUI hides cards instead of throwing. |
| 11 | Render loop limit | RenderStepped visibility loop enforces `cardViewportLimit`. |
| 12 | B during overlay | B key returns early while `overlayOpen()` is true so toggles do not stack behind overlays. |
| 13 | Talk attribute | `HG_TalkOpen` attribute checked in pcall; truthy values hide cards. |
| 14 | B viewport limit | B toggle applies the same viewport card limit as redraw and RenderStepped. |
| 15 | Collection scroll clamp | `layoutFilters` clamps `scroll.CanvasPosition` to the resized canvas after layout. |
| 16 | closePage grid scroll | `closePage` resets collection `scroll.CanvasPosition` to zero with detail scroll. |
| 17 | togglePage reflow | Reopening the visible page re-runs `layoutDetail()` when the detail is open. |
| 18 | Server `of()` pcall | `of(player)` wraps `saved(player)` in pcall with nil fallback. |
| 19 | Server push tables | `push` repairs missing `party`, `met`, `bond` and `mode` tables before writing attributes. |
| 20 | Server reveal pcall | `addBond` wraps `revealEvent:FireClient` in pcall. |

## Owner Studio Play checks

1. Open a met girl's detail at 320 px phone width and at 1920 px; confirm card sits above the description, vertical scroll reaches the bottom, no sideways scroll.
2. Check 1-3 party cards on a narrow window (below 700 px) and normal 1280/1920; only cards that fit show, and they clear the board, portal and HUD.
3. Press B with no overlay open, then press B while a talk box or reveal/edge panel is open; confirm state does not flip behind the overlay and cards return hidden/shown correctly on close.
4. Open and close the collection, scroll the grid, close and reopen; confirm grid scroll resets to top and detail scroll resets when closed.
5. Trigger a bond reveal (or use a test hook) and confirm no red Output from server FireClient, save or attribute errors.

TEST ONLY. 0 Studio Play frames. No Studio writes, no save, no publish.
