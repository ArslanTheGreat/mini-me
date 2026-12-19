# Card audit pass 43 - round 05

- **Topic:** Detail metrics card origin at 320 and 1920
- **Test:** `scripts/test/test_card_pass43_round05.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** detailMetrics exposes centered cardX and cardY; card stays inside inner width.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-05/checks.log`
