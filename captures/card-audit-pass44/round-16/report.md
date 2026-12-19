# Card audit pass 44 - round 16

- **Topic:** closePage mid-grid scroll helper
- **Test:** `scripts/test/test_card_pass44_round16.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** resetCollectionScroll resets mid-grid scroll from closePage before EdgeMenu clear.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-16/checks.log`
