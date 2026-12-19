# Pass 59 round 13

- Test: `scripts/test/test_card_pass59_round13.py`
- Fault/Fix: An old array-shaped revealed list migrates through the same flag normalizer. rawRevealed = normalizeSavedFlagList(rawRevealed) reuses the keyed/legacy/array normalizer before the roster loop.
- TEST ONLY, 0 Studio Play frames.
