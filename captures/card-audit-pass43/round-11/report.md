# Card audit pass 43 - round 11

- **Topic:** RenderStepped viewport limit
- **Test:** `scripts/test/test_card_pass43_round11.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** RenderStepped visibility loop hides cards above the viewport limit.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-11/checks.log`
