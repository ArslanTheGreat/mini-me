# Card audit pass 43 - round 07

- **Topic:** Detail maxCardW at 320 and 1920
- **Test:** `scripts/test/test_card_pass43_round07.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** detailMetrics returns maxCardW; 320 gives 166x252 and 1920 gives 243x368.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-07/checks.log`
