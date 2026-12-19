# Card audit pass 43 - round 16

- **Topic:** closePage resets collection scroll
- **Test:** `scripts/test/test_card_pass43_round16.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** closePage resets the collection scroll position along with detail scroll.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-16/checks.log`
