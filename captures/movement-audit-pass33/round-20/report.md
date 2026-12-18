# Movement audit pass 33 round 20 (TEST ONLY)

Fix commit: 72afa170

Round 20: Landing.heightFor sanitizes a non-number, table, NaN or infinite speed down before the square. Fault: landing.heightFor sanitizes a non-number, table, NaN or infinite speed down before the square. Fix: landing.heightFor sanitizes a non-number, table, NaN or infinite speed down before the square. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump from low and high spots; the fall height used for dust and roll matches the drop. Check in clips 8865 to 8868.
