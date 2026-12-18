# Movement audit pass 26 round 05 (TEST ONLY)

Fix commit: 199a2e0f

Round 05: MoveFeel.armFrame rejects a corrupted non-finite arm weight. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with arms active: the 0.12 s fade in and 0.20 s fade out are unchanged; probe a NaN stored weight and the arms fade up from 0 with no NaN C0.
