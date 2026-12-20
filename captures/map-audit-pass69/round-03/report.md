# Map Audit Pass 69 - round 03

- **Check:** Zone volumes and constants from code.
- **Result:** PASS. Zone volumes match ZoneSoundscape and Deepworks formulas (cinder wind/drip/rumble by level, abyss ocean/sonar depths and factor, street 0.2, indoor 0.06) with radius/fade constants.
- **Commit:** `397829d02`.
- **Test:** `scripts/test/test_map_pass69_round03.py`.
- **Rules:** TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Docs and tests only; no game value changed.
