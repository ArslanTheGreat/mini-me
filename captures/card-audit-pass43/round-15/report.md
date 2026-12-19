# Card audit pass 43 - round 15

- **Topic:** Collection layout scroll clamp
- **Test:** `scripts/test/test_card_pass43_round15.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** layoutFilters clamps scroll CanvasPosition after resizing collection scroll.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-15/checks.log`
