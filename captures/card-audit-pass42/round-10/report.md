# Card audit pass 42 - round 10

- **Topic:** talk box hide and placement
- **Test:** `scripts/test/test_card_audit_pass42_round10.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add safeShown pcall helper and hide floating cards while HG_TalkScreen/HG_TalkBox is visible; 1-3 cards clear board, portal and top/bottom HUD.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-10/checks.log`
