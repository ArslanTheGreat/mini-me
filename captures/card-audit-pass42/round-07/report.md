# Card audit pass 42 - round 07

- **Topic:** detail card scale fit guard
- **Test:** `scripts/test/test_card_audit_pass42_round07.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** CardArt fit rejects NaN, infinite or sub-1 UIScale; detail card fills its 166 x 252 and 243 x 368 slots at both widths.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-07/checks.log`
