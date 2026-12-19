# Card audit pass 44 - round 14

- **Topic:** EdgeMenu attribute pcall guard
- **Test:** `scripts/test/test_card_pass44_round14.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** EdgeMenu attribute read is pcall guarded before legacy shown checks.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-14/checks.log`
