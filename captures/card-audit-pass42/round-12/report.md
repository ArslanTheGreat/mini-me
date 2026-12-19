# Card audit pass 42 - round 12

- **Topic:** openPage hook pcall
- **Test:** `scripts/test/test_card_audit_pass42_round12.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** openPage wraps HG_closePanels and HG_openBag calls in pcall so a bad hook cannot block the collection opening.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-12/checks.log`
