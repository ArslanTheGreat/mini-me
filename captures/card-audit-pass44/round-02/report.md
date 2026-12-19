# Card audit pass 44 - round 02

- **Topic:** Face row minimum size and unique names
- **Test:** `scripts/test/test_card_pass44_round02.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** FACE_ROW_MIN and unique non-empty row names reject zero or duplicate rows.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-02/checks.log`
