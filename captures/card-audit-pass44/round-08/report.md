# Card audit pass 44 - round 08

- **Topic:** Detail metrics viewport fields
- **Test:** `scripts/test/test_card_pass44_round08.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** detailMetrics returns sanitized viewW and viewH fields.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-08/checks.log`
