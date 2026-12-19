# Card audit pass 42 - round 04

- **Topic:** face line shrink-to-fit
- **Test:** `scripts/test/test_card_audit_pass42_round04.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Add CardArt.fitLineSize; rarity, ability and stats shrink 12 -> 11 -> 10 px before truncation inside 62/108 px rows.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-04/checks.log`
