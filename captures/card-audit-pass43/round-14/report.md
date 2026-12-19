# Card audit pass 43 - round 14

- **Topic:** B toggle viewport limit
- **Test:** `scripts/test/test_card_pass43_round14.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** B toggle applies cardViewportLimit like redraw and RenderStepped.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-14/checks.log`
