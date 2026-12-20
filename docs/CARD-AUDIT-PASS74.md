# Card Audit Pass 74 — one-command card lane status, orphan collection and broken-pair proof

Base: `bed80a7a1` (Card Audit Pass 73). Fresh origins `647cd1e69`, `26646afc4` and `c7c55d0e3` merged keeping both sides before push. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source behaviour changed.

## Target 1 — one status command for the card lane

Added `scripts/test/card_lane_status.py`. Command: `python3 scripts/test/card_lane_status.py`.

It reports in one run:
- every BETA/map lane pair: byte-identical (`SAME`) or not (`DIFF`);
- drift guard and currency guard passing;
- the count mirror matching (real suite count, README and progress feed);
- the open owner items (outside-lane notes and Studio Play checks owed);
- one short summary line at the end with a clear `CARD LANE STATUS: OK` or `CARD LANE STATUS: FAIL`.

The command writes no files and exits 0 on OK, 1 on FAIL. Output from the real run:

```
PAIR CardArt: SAME
PAIR CardArtIds: SAME
PAIR GirlCardsClient: SAME
PAIR GirlCompanions: SAME
PAIR GirlCards: SAME
PAIR FindTruth: SAME
PAIR FindGround: SAME
PAIR Roster: SAME
DRIFT GUARD OK
CURRENCY GUARD OK
COUNT MIRROR real=10918 readme=10918 feed=10918 OK
OPEN OWNER ITEM 1: Save.hydrate rejects non-table cards (reported only, outside lane).
OPEN OWNER ITEM 2: HG_TalkOpen has no writer (reported only, outside lane).
OPEN OWNER ITEM 3: HUD toast 16 against server 14, server 14 is right (reported only, outside lane).
OPEN OWNER ITEM 4: TahaLaptop Studio Play checks owed: full card lane, Great Tree route/death/travel, card page overlay, older phone checks.
CARD LANE STATUS: OK - 8/8 pairs SAME, drift guard OK, currency guard OK, count mirror OK, 4 open owner items
```

Capture: `captures/card-audit-pass74/status.log`.

## Target 2 — no orphan tests or guards in the card lane

Found two card lane test/guard files that the default test run (`python3 -m unittest discover -s scripts/test`) did not collect as tests, because their names do not start with `test_`:
- `scripts/test/card_pass73_e2e.py` — the pass 73 one-run end-to-end lane script.
- `scripts/test/card_pass68_guard.py` — the currency/drift guard module (it was imported by a test, but not collected as its own test).

Added `scripts/test/test_card_pass74_lane_collected.py` to the default run. It collects both orphan files and checks every lane pair:
- `test_currency_drift_guard_collected` runs `card_pass68_guard.errors()`;
- `test_e2e_run_collected` runs `card_pass73_e2e.py` as one process and confirms `ONE RUN: 9/9 steps OK in order`;
- `test_all_lane_pairs_byte_identical` compares every BETA/map lane pair byte for byte, so the default run catches a broken pair.

The pin-only `card_pass*_pin.py` files are helper modules for collected tests, not tests or guards themselves, and stay as helpers.

## Target 3 — default run catches a broken pair on a scratch copy

Proof was done on a scratch copy only, never on main files. A scratch copy of the card lane test tree was made under `/tmp` and run with the default command `python3 -m unittest discover -s scripts/test` (1629 lane tests collected in the scratch copy). In that copy only, one lane map copy (`projects/hidden-gems/Client/GirlCompanions.luau`) was deliberately made different by appending a byte.

- On the scratch copy with the broken pair, the default run failed: `Ran 1629 tests FAILED (failures=188, skipped=34)`. The failure list included `test_all_lane_pairs_byte_identical` in `test_card_pass74_lane_collected.py` plus the old mirror checks. Log: `captures/card-audit-pass74/scratch-broken.log`.
- The pair was restored in the scratch copy from the BETA copy, byte-identical. The same default run passed: `Ran 1629 tests OK (skipped=34)`. Log: `captures/card-audit-pass74/scratch-restored.log`.
- Main files were never changed; all 8 pairs on main remain byte-identical and the status command prints `CARD LANE STATUS: OK`. Note: main already holds some pre-existing outside-lane failures in the full default run (for example DeepGates and old pickaxe tests); the scratch proof uses the card lane test tree so the restored default command can pass cleanly without touching outside-lane files.

## Target 4 — exact command in handoff and current docs

The exact command `python3 scripts/test/card_lane_status.py` is written into `docs/BUCK-HANDOFF.md` and `docs/CURRENT-STATE.md`, so pBuf can run it first thing after a pull.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `bed80a7a1` and all failed before pass 74 artifacts existed (`captures/card-audit-pass74/fail-first.log`, `failures=20`).
- Focused pass 74 tests: 20 OK. Full default run: see proof capture; default run count mirror matches.
- Status command output captured in `captures/card-audit-pass74/status.log`; scratch broken and restored logs in the same capture folder.
- 20 TEST ONLY ledger rows and count mirror handled in the close-out. No Studio Play frames, no Studio writes, no save, no publish.
