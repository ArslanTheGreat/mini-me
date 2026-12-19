# Card audit pass 44 - round 13

- **Topic:** HG_TalkOpen early normalized helper
- **Test:** `scripts/test/test_card_pass44_round13.py`
- **Result:** OK after fix; failed first at HEAD (`captures/card-audit-pass44/fail-first.log`)
- **Fix:** talkFlagOpen pcalls HG_TalkOpen and normalizes truthy strings before reveal checks.
- **Scope:** TEST ONLY, 0 Studio Play frames; no save, no publish.
- **Log:** `captures/card-audit-pass44/round-13/checks.log`
