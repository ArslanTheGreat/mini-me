# Card audit pass 44 - round 15

- **Topic:** HG_TalkOpen late normalized path
- **Test:** `scripts/test/test_card_pass44_round15.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** Late HG_TalkOpen path also calls the normalized talkFlagOpen helper.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-15/checks.log`
