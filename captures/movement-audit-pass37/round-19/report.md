# Movement audit pass 37 round 19 (TEST ONLY)

Fix commit: 54acff1a

Round 19: Landing.countDeath sanitizes stored p[key] type, finiteness and sign before incrementing. Fault: A table, boolean, NaN, infinite or negative stored death count errored or poisoned the count. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Die and respawn; death counter reads bad stored deaths as zero and increments once. Check in clips 8865 to 8868.
