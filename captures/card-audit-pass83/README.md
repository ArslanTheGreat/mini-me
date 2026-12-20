# Card Audit Pass 83 captures (TEST ONLY)

- `before.log`: real base data read: counts, starter, MEET_RADIUS, rank letters, names, colours, price, 39 direct ability matches and 4 design differences.
- `fail-first.log`: 20 Pass 83 rounds failed on the real pre-fix head (20 failures).
- `checker.log`: one-line roster checker OK result.
- `focused.log`: 20 Pass 83 rounds OK after close-out.
- `card-suite.log`: full card suite.
- `proof-ledger.log`: `python3 scripts/proof_ledger.py --check`.
- `queue.log`: `python3 scripts/queue_check.py`.
- `merge-heading.log`: fresh origin check and merge note before push.
