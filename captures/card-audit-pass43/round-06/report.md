# Card audit pass 43 - round 06

- **Topic:** Detail scroll NaN-safe clamp
- **Test:** `scripts/test/test_card_pass43_round06.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** clampDetailScroll guards NaN/inf and layoutDetail uses it.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-06/checks.log`
