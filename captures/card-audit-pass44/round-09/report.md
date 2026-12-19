# Card audit pass 44 - round 09

- **Topic:** Card viewport slot thresholds 700 and 1280
- **Test:** `scripts/test/test_card_pass44_round09.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** cardViewportSlots uses 700 px and 1280 px thresholds for 1/2/3 cards.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-09/checks.log`
