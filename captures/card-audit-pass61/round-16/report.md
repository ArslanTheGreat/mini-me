# Pass 61 round 16

- Test: `scripts/test/test_card_pass61_round16.py`
- Fault/Fix: openPage closes TalkBox through its own guarded hide call. Added closeTalkPrompt with guarded TalkBox require and pcall(talkBox.hide).
- TEST ONLY, 0 Studio Play frames.
