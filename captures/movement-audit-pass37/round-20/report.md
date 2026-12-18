# Movement audit pass 37 round 20 (TEST ONLY)

Fix commit: 54acff1a

Round 20: Landing.landed guards Humanoid.Health type and finiteness before applying damage. Fault: A table, boolean, NaN or infinite Humanoid.Health errored or poisoned the damage subtraction. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fall and take damage; landed skips bad non-finite Health and never errors. Check in clips 8865 to 8868.
