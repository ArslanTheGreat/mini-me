# Card Audit Pass 82 - the 7 card-lane rows and the drawn card box check (TEST ONLY)

Base: `a08610299` (Card Audit Pass 81). Artifact: `c204f83b4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. No art file, palette, font or art contract changed. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine are untouched.

## Target 1 - run the 7 card-lane rows with real Luau on PATH

The table in `docs/SUITE-HEALTH.md` lists 7 card-lane rows. All 7 were run on the real base head with `/tmp/luau-pass77/luau` first on `PATH`; the raw output is `captures/card-audit-pass82/before-seven.log`. Three rows are already green after Pass 81 made the Board heading carry the earlier card pass names; four rows fail on base.

| Row | Test | File and line on base | Base result | Failure text / why |
| --- | --- | --- | --- | --- |
| 1 | `test_card_pass77_round20.T.test_closeout` | `scripts/test/test_card_pass77_round20.py:21` | green (stale table row) | Health table expected `newest FROM BUCK heading must carry pass 77 or a later card pass`; Pass 81 heading carries pass 77, 78, 79 and 80, so it passes now. |
| 2 | `test_card_pass78_round20.T.test_closeout` | `scripts/test/test_card_pass78_round20.py:20` | green (stale table row) | Health table expected pass 78 or 79 in the newest heading; Pass 81 heading carries both, so it passes now. |
| 3 | `test_card_pass80_round20.T.test_round20` | `scripts/test/test_card_pass80_round20.py:24` (CST assertion; heading checks lines 24 to 26) | green (stale table row) | Health table expected `CST` in the newest FROM: BUCK heading and pass 80 plus `OWNER-DECISIONS.md`; Pass 81 heading carries all, so it passes now. |
| 4 | `test_hud_icons.HudCurrencyIcons.test_one_glyph_chip_per_currency` | `scripts/test/test_hud_icons.py:31` | FAIL | `AssertionError: '{"Glimmer","✦"' not found`; current `HudClient.luau:37` has `{"EXP","✦"`, because Glimmer was renamed EXP. |
| 5 | `test_play_fault_fixes.PlayFaultFixes.test_mica_lead_card_clears_the_spawn_board` | `scripts/test/test_play_fault_fixes.py:211` (regex line 210) | FAIL | `AssertionError: unexpectedly None : lead companion card offset must exist`; regex `[0-9.]+` rejects `-1.7` in `[1] = CFrame.new(4.8, -1.7, 5.8)` at `GirlCompanions.luau:686`. |
| 6 | `test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset` (`path='GirlCompanions.luau'`, BETA) | `scripts/test/test_walkaround_run4.py:34` | FAIL | `Regex didn't match ... lead card offset present`; same unsigned regex rejects `-1.7`. |
| 7 | `test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset` (`path='GirlCompanions.luau'`, map) | `scripts/test/test_walkaround_run4.py:34` | FAIL | Same subtest failure on the byte-identical map copy. |

Before failing count: the health table listed **7** failing card-lane rows; on the real base head **4** of those 7 failed with real Luau on `PATH`. After the fixes **0** of the 7 fail; all **7** are green.

## Target 2 - classification and fixes

All four failing rows are **stale tests that expect old behaviour**. None of the 7 is a plain card-source fault, and none fails only because of a mock.

- **Rows 1 to 3 (stale health-table rows):** the tests already pass on base because Pass 81 fixed the newest Board heading. No test change was made. The Pass 82 heading keeps `pass 77`, `pass 78`, `pass 79`, `pass 80`, `pass 81`, `CST` and `OWNER-DECISIONS.md` in view so they stay green.
- **Row 4 (`scripts/test/test_hud_icons.py`):** stale test expected the old `Glimmer` chip. `HudClient.luau:37` already shows `{"EXP","✦"` (the card/tool currency was renamed EXP; `CHIP_SOURCE` uses `EXP`). Fixed the test data to `(("Shards","◆"),("EXP","✦"),("Lumen","●"),("ClaimTrickle","+"),("BETA_Cores","C"))` and `WORDS` to include `EXP`. The one-glyph-per-currency assertion still checks every chip; no assertion was deleted or softened.
- **Row 5 (`scripts/test/test_play_fault_fixes.py`):** stale regex and old expected offset (`x >= 5.6`, `z == 4.4`) did not match the current Pass 41 lead offset `CFrame.new(4.8, -1.7, 5.8)` in `GirlCompanions.luau:686` (BETA and map byte-identical). Fixed the regex to accept a signed number and assert the current exact offset: `x == 4.8`, `y <= 1.2`, `z == 5.8`. The exact offset and clearance checks are stronger than before.
- **Rows 6 and 7 (`scripts/test/test_walkaround_run4.py`):** stale regex `[0-9.]+` did not allow the negative `-1.7`; line 33 already asserts the exact current `[1] = CFrame.new(4.8, -1.7, 5.8)` for both BETA and map subtests. Fixed line 34 to allow an optional minus sign on each coordinate. No assertion was weakened.
- **Proof green:** `captures/card-audit-pass82/after-seven.log` shows 6 methods (7 rows including two subtests) `OK` with real Luau on `PATH`, and `captures/card-audit-pass82/focused.log` shows 20/20 Pass 82 rounds `OK`.
- **Out of lane:** `test_walkaround_run4.py` still has its separate `RusticLook.luau` map-copy row failing in the whole module; that is not one of the 7 card-lane rows (it is a world/map pair failure), and neither RusticLook file was touched.

## Target 3 - drawn card at 132 px and 264 px and the new box checker

`scripts/test/card_box_check.py` runs the real `CardArt.draw` under Luau for all 43 drawn cards with `met = true`, `count = 3`, `bond = 0.5`, at the two real slot sizes: **132 x 200 at UIScale 1.0** (phone) and **264 x 400 at UIScale 2.0** (tablet). For every visible Frame/TextLabel/ImageLabel shape it computes the axis-aligned box (including anchor point and rotation), scales it for that slot, and checks it stays inside `0..W`, `0..H`. It also requires the family crest (`Hero/Crest`), the first-letter badge (`Hero letter`) and the name (`Hero name`) at both sizes.

- **Box check result:** **CARD BOX CHECK: OK 43/43 girls at 132x200 scale 1.0 and 264x400 scale 2.0** - 86 size checks, **0 shapes outside the card box**, **0 cards outside**; crest, first-letter badge and name sit inside for every girl at both sizes (`captures/card-audit-pass82/box-check.log` and `box-check.json`).
- **Example boxes (anwe, same layout for all 43):** crest `6..26, 6..26` at 132 and `12..52, 12..52` at 264; first-letter badge `108..126, 6..24` at 132 and `216..252, 12..48` at 264; name box `12..96, 117..149` at 132 and `24..192, 234..298` at 264. All are inside the card box.
- **Checker line added to the card suite:** `scripts/test/card_lane_status.py` now prints `CARD BOX CHECK: OK 43/43 girls ... 0 shapes outside the card box` and fails status if any card shape is outside or any mark is missing. `scripts/test/test_card_box_check.py` runs the same check in the card suite and asserts the checker prints FAIL for an out-of-box fixture and OK for the real result.

## Target 4 - before/after counts, report and count mirror

- **Before and after failing count:** **4 -> 0** failing rows of the 7 on base (real Luau on `PATH`); health-table count **7 -> 0** card-lane rows green (3 were already green, 4 fixed).
- **Box check result:** **43/43 girls**, **86/86 slot checks**, **0 shapes outside**, marks inside; no shape outside the card box at either 132 x 200 or 264 x 400.
- **Count mirror:** base 11378 + 20 Pass 82 round tests + 2 box tests = **11400** before the fresh origin merge; after merging fresh origin NPC Audit Pass 70 (+20 tests) the merged count mirror is **11420** Python tests in `README.md` and `projects/hidden-gems/progress.json`; `test_count_mirror.py` and `card_lane_status.py` agree at 11420.
- **20 fail-first rounds:** `captures/card-audit-pass82/fail-first.log`: `Ran 20 tests ... FAILED (failures=20)` on the real pre-fix head (checker file absent, old test expectations in place). After close-out: `captures/card-audit-pass82/focused.log` `Ran 20 tests ... OK`.
- **Gates and push:** `proof_ledger --check` clean (`captures/card-audit-pass82/proof-ledger.log`), `queue_check` `QUEUE OK` (`captures/card-audit-pass82/queue.log`), `card_lane_status.py` OK with box check OK, full card suite green (`captures/card-audit-pass82/card-suite.log`), fresh origin `0e89b4179` (NPC Audit Pass 70, +20 tests) merged keeping both sides in merge commit `abcc2a833` before push and pushed as `HEAD:main` (merge note in `captures/card-audit-pass82/merge-heading.log`).
