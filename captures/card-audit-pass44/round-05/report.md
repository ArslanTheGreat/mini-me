# Card audit pass 44 - round 05

- **Topic:** Detail finite viewport sanitizer
- **Test:** `scripts/test/test_card_pass44_round05.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** finiteViewport sanitizes NaN, infinite and non-number viewports before metrics.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-05/checks.log`
