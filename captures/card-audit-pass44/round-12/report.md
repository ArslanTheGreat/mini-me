# Card audit pass 44 - round 12

- **Topic:** B same-frame visibility apply
- **Test:** `scripts/test/test_card_pass44_round12.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** B toggle calls applyCardVisibility before printing for same-frame hide.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-12/checks.log`
