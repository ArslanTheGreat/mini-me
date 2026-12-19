# Card audit pass 42 - round 13

- **Topic:** closePage attribute pcall
- **Test:** `scripts/test/test_card_audit_pass42_round13.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** closePage wraps the EdgeMenu CARDS clear in pcall and still hides the page and syncs the layer.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-13/checks.log`
