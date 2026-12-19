# Card audit pass 43 - round 12

- **Topic:** B ignores toggle during overlay
- **Test:** `scripts/test/test_card_pass43_round12.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** B returns early while overlayOpen() is true so toggles cannot stack.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-12/checks.log`
