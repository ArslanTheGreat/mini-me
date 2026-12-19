# Card audit pass 42 - round 19

- **Topic:** server remote pcall handlers
- **Test:** `scripts/test/test_card_audit_pass42_round19.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** State, SetParty and SetMode remote handlers wrap work in pcall and return failedState with a safe table on error.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-19/checks.log`
