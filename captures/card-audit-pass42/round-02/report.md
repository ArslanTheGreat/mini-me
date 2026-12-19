# Card audit pass 42 - round 02

- **Topic:** hero name fit fallback
- **Test:** `scripts/test/test_card_audit_pass42_round02.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add CardArt.heroNameFits measuring at 13 px inside 84 x 32; impossible names truncate AtEnd, normal names keep the full two-line wrap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-02/checks.log`
