# Card audit pass 44 - round 11

- **Topic:** RenderStepped hidden card restore
- **Test:** `scripts/test/test_card_pass44_round11.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** RenderStepped restores a hidden card when the viewport crosses back above a limit.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-11/checks.log`
