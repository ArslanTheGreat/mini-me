# Card audit pass 42 - round 14

- **Topic:** spawn starts disabled
- **Test:** `scripts/test/test_card_audit_pass42_round14.py`
- **Result:** OK (after fix; fail-first saved in `captures/card-audit-pass42/fail-first.log`)
- **Fix:** Newly built floating card gui starts Enabled = false until the show rule runs; B toggle and overlay show rule stay.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass42/round-14/checks.log`
