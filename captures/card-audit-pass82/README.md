# Card Audit Pass 82 captures (TEST ONLY)

- `before-seven.log`: exact 7 card-lane rows run with real Luau on PATH at base `a08610299`: 3 green, 4 failures.
- `after-seven.log`: same rows green after the stale-test fixes.
- `fail-first.log`: 20 Pass 82 rounds failed before the fixes (real pre-fix head, checker absent).
- `focused.log`: 20 Pass 82 rounds OK after close-out.
- `card-suite.log`: full card suite.
- `box-check.log`, `box-check.json`: drawn-card box check for all 43 girls at 132x200 scale 1.0 and 264x400 scale 2.0.
- `proof-ledger.log`: `python3 scripts/proof_ledger.py --check`.
- `queue.log`: `python3 scripts/queue_check.py`.
- `merge-heading.log`: fresh origin check and merge note before push.
