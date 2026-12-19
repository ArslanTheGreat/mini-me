# Card audit pass 43 - round 13

- **Topic:** HG_TalkOpen attribute hide guard
- **Test:** `scripts/test/test_card_pass43_round13.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass43/fail-first.log`)
- **Fix:** HG_TalkOpen attribute checked in pcall; truthy values hide cards.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass43/round-13/checks.log`
