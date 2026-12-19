# Card audit pass 42 - round 16

- **Topic:** openPage EdgeMenu order
- **Test:** `scripts/test/test_card_audit_pass42_round16.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** openPage sets EdgeMenu CARDS before showing the page so floating cards hide on the same frame; closePage still clears it.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-16/checks.log`
