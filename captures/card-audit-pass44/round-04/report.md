# Card audit pass 44 - round 04

- **Topic:** Face stats slack guard
- **Test:** `scripts/test/test_card_pass44_round04.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** faceSlackOk rejects missing or zero stats and requires at least 2 px.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-04/checks.log`
