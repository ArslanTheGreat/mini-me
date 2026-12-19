# Card audit pass 43 - round 04

- **Topic:** Stats row bottom slack
- **Test:** `scripts/test/test_card_pass43_round04.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** CardArt.HERO_STATS and faceBottomSlack keep 2 px bottom margin in DATA.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-04/checks.log`
