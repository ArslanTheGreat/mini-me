# Card audit pass 42 - round 06

- **Topic:** layoutDetail uses metrics maxScroll
- **Test:** `scripts/test/test_card_audit_pass42_round06.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** layoutDetail clamps scroll to metrics maxScroll, keeps Y-only scroll and ScrollingEnabled true at both widths.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-06/checks.log`
