# Card audit pass 43 - round 10

- **Topic:** safeReveal overlay pcall before legacy shown
- **Test:** `scripts/test/test_card_pass43_round10.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** safeReveal pcall guards the three reveal screens before legacy shown calls.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-10/checks.log`
