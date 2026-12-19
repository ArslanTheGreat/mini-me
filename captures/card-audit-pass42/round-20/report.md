# Card audit pass 42 - round 20

- **Topic:** server Studio hook pcall
- **Test:** `scripts/test/test_card_audit_pass42_round20.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Studio BindableFunction hook wrapper pcalls each hook and returns error text instead of throwing; all six hook names stay.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-20/checks.log`
