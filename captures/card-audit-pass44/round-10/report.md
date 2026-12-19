# Card audit pass 44 - round 10

- **Topic:** Central applyCardVisibility in redraw
- **Test:** `scripts/test/test_card_pass44_round10.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** applyCardVisibility computes show and slot limit in one function used by redraw.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-10/checks.log`
