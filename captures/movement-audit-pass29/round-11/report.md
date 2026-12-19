# Movement audit pass 29 round 11 (TEST ONLY)

Fix commit: 167a1e5b

Round 11: stanceAllows lowercases and trims the string attribute before comparing it with stand. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch, prone and stand: whitespace around the stance attribute still restores the stride on stand. Check planted feet and stride in clips 8865 to 8868.
