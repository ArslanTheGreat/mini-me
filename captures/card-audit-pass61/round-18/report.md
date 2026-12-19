# Pass 61 round 18

- Test: `scripts/test/test_card_pass61_round18.py`
- Fault/Fix: the reveal guard still runs before closing talk and drawing the page. Reveal guard still returns before closeTalkPrompt and page draw.
- TEST ONLY, 0 Studio Play frames.
