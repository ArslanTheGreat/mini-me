# Card audit pass 43 - round 20

- **Topic:** Server reveal FireClient pcall
- **Test:** `scripts/test/test_card_pass43_round20.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** addBond wraps revealEvent:FireClient in pcall.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-20/checks.log`
