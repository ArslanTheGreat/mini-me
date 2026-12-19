# Card audit pass 43 - round 03

- **Topic:** Face split top image bottom text
- **Test:** `scripts/test/test_card_pass43_round03.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** CardArt.faceSplitOk guards HERO above DATA with equal x/w and taller image half.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-03/checks.log`
