# Pass 61 round 20

- Test: `scripts/test/test_card_pass61_round20.py`
- Fault/Fix: after talk close and page close the B overlay and talk box state are clean. TalkBox hide clears visible and TalkOpen; closePage clears EdgeMenu and B guard stays intact.
- TEST ONLY, 0 Studio Play frames.
