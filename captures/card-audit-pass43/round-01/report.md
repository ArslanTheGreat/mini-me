# Card audit pass 43 - round 01

- **Topic:** Face rows inside lower DATA half
- **Test:** `scripts/test/test_card_pass43_round01.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** CardArt.FACE_ROWS declares seven rows; all fit 128 x 84 DATA with no overlap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-01/checks.log`
