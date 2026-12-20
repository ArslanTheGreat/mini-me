# Card Audit Pass 74 captures

- `fail-first.log`: 20 pass 74 rounds failed first on clean base `bed80a7a1` (failures=20).
- `status.log`: one-command output of `python3 scripts/test/card_lane_status.py` (CARD LANE STATUS: OK).
- `focused.log`: focused pass 74 20 tests OK.
- `collected.log`: default run collection of `card_pass73_e2e.py` and `card_pass68_guard.py` via `test_card_pass74_lane_collected.py` (3 tests OK).
- `card-suite.log`: full card suite on main (1627 tests OK, skipped=34).
- `scratch-broken.log`: scratch copy with one lane pair deliberately different; default discover failed and named `test_all_lane_pairs_byte_identical`.
- `scratch-restored.log`: scratch pair restored; same default discover passed (`Ran 1629 tests OK (skipped=34)`).
- `real-proof.log`: combined proof.
- `heading.log`: Central-time FROM: BUCK close-out heading.
- `heading.log`: Central-time FROM: BUCK close-out heading.
- `merge-heading.log`: fresh origin merge `647cd1e69` in `70975801c` keeping both sides, final count 10878.
- `merge2-heading.log`: second fresh origin merge `26646afc4` in `810622355` keeping both sides, final count 10898.
- `merge3-heading.log`: third fresh origin merge `c7c55d0e3` in `5188c8b74` keeping both sides, final count 10918.
