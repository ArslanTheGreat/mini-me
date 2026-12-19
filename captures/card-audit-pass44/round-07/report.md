# Card audit pass 44 - round 07

- **Topic:** Same-card reopen non-finite scroll reset
- **Test:** `scripts/test/test_card_pass44_round07.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** openDetail resets a NaN or infinite scroll position when reopening the same card.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-07/checks.log`
