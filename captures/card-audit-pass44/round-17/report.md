# Card audit pass 44 - round 17

- **Topic:** Visible page reopen detail reflow helper
- **Test:** `scripts/test/test_card_pass44_round17.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** reflowVisibleDetail re-runs layoutDetail when visible page reopens.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-17/checks.log`
