# Pass 61 round 19

- Test: `scripts/test/test_card_pass61_round19.py`
- Fault/Fix: talk close uses TalkBox.hide and never writes HG_TalkOpen in the card client. closeTalkPrompt uses TalkBox.hide and the card client does not write HG_TalkOpen.
- TEST ONLY, 0 Studio Play frames.
