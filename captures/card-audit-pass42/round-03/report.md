# Card audit pass 42 - round 03

- **Topic:** rank badge and token geometry
- **Test:** `scripts/test/test_card_audit_pass42_round03.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add CardArt.HERO_RANK and CardArt.HERO_TOKEN constants used by draw; rank and token stay inside DATA and never overlap.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-03/checks.log`
