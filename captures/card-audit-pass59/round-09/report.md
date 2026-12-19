# Pass 59 round 09

- Test: `scripts/test/test_card_pass59_round09.py`
- Fault/Fix: Old save ids miner and fighter migrate to mica and pippa. Added LEGACY_IDS = { miner = "mica", fighter = "pippa" }, knownCardId and legacy key copying in normalizeSavedFlagList.
- TEST ONLY, 0 Studio Play frames.
