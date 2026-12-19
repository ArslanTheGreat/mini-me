# Card audit pass 42 - round 01

- **Topic:** DATA clipping and face row bounds
- **Test:** `scripts/test/test_card_audit_pass42_round01.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add data.ClipsDescendants = true; all face text rows stay inside DATA with no overlap at 132 x 200.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-01/checks.log`
