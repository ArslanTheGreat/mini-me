# Card audit pass 44 - round 06

- **Topic:** Detail reflow on camera viewport resize
- **Test:** `scripts/test/test_card_pass44_round06.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** bindDetailViewport reflows open detail when camera ViewportSize changes.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-06/checks.log`
