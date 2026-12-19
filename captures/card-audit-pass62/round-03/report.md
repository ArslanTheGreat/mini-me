# Pass 62 round 03

- Test: `scripts/test/test_card_pass62_round03.py`
- Fault/Fix: overlong title falls back to 12 px with the whole name, never dots. Added 12 px fallback block keeping full displayName and TextTruncate None.
- TEST ONLY, 0 Studio Play frames.
