# Card audit pass 44 - round 03

- **Topic:** Face split finite rectangles and zero gap
- **Test:** `scripts/test/test_card_pass44_round03.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** faceSplitOk validates finiteRect for HERO and DATA and requires zero gap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-03/checks.log`
