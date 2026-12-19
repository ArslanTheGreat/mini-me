# Card audit pass 44 - round 20

- **Topic:** Server reveal pcall failure log
- **Test:** `scripts/test/test_card_pass44_round20.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** addBond logs reveal FireClient pcall failures.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-20/checks.log`
