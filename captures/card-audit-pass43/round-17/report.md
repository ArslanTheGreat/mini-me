# Card audit pass 43 - round 17

- **Topic:** togglePage reflows open detail
- **Test:** `scripts/test/test_card_pass43_round17.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** togglePage re-runs layoutDetail when the detail is open and page visible.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-17/checks.log`
