# Card audit pass 43 - round 09

- **Topic:** Narrow viewport card limit helper and redraw
- **Test:** `scripts/test/test_card_pass43_round09.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** cardViewportLimit caps 1/2/3 cards by viewport width; redraw enforces it.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-09/checks.log`
