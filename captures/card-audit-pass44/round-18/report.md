# Card audit pass 44 - round 18

- **Topic:** Server of() broken save type guard
- **Test:** `scripts/test/test_card_pass44_round18.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** of(player) drops a broken non-table save from pcall(saved).
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-18/checks.log`
