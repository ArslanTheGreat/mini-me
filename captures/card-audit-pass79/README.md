# Card Audit Pass 79 captures

TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

- `fail-first.log`: 20 pass 79 round tests failed on clean base before pass 79 artifacts (`failures=19, errors=1`).
- `focused.log`: focused pass 79 20 tests OK.
- `audit.log`: `python3 scripts/test/card_text_audit.py` summary (431 visible strings, 43 girls, 922 fit rows, 18 wrapped ability sentences, 0 clipped, 0 faults).
- `audit.json`: full audit data from `card_text_audit.py --json`.
- `audit-write.log`: `card_text_audit.py --write` output that rebuilt `docs/CARD-TEXT-AUDIT.md`.
- `card-suite.log`: full card suite result.
- `status.log`: `card_lane_status.py` output (pairs SAME, count mirror OK, art files/ids line).
- `proof-ledger.log`: `proof_ledger.py --check` output.
- `queue.log`: `queue_check.py` output.
- `mirror-heading.log`: count mirror and claim heading tests (7 OK).
- `merge-heading.log`: fresh origin merge note when applicable.
