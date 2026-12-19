# Card audit pass 42 - round 09

- **Topic:** finite CFrame trail guard
- **Test:** `scripts/test/test_card_audit_pass42_round09.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add finiteCFrame fallback for bad target or lerp frames; 1-3 party offsets still clear margins and do not overlap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-09/checks.log`
