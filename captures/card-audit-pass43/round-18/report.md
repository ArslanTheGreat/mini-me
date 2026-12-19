# Card audit pass 43 - round 18

- **Topic:** Server of() saved pcall
- **Test:** `scripts/test/test_card_pass43_round18.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** of(player) wraps saved(player) in pcall with nil fallback.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-18/checks.log`
