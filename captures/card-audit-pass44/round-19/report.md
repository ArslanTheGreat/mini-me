# Card audit pass 44 - round 19

- **Topic:** Server push clean party before concat
- **Test:** `scripts/test/test_card_pass44_round19.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** push filters party to non-empty strings before table.concat attributes.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-19/checks.log`
