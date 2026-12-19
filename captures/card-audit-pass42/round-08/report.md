# Card audit pass 42 - round 08

- **Topic:** closePage clears detail and scroll
- **Test:** `scripts/test/test_card_audit_pass42_round08.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** closePage clears detailCard and detailPage children and resets detailScroll.CanvasPosition to zero.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-08/checks.log`
