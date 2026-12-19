# Card audit pass 43 - round 02

- **Topic:** faceRowsFit bounds and overlap guard
- **Test:** `scripts/test/test_card_pass43_round02.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** CardArt.faceRowsFit checks bounds and pairwise overlap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-02/checks.log`
