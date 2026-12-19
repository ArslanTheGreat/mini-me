# Movement audit pass 37 round 12 (TEST ONLY)

Fix commit: 54acff1a

Round 12: Landing.start sanitizes stored state.fallSpeed before math.max. Fault: A table, boolean, NaN or negative stored state.fallSpeed errored in math.max. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fall and land; stored fall speed falls back to zero on bad types and never errors in math.max. Check in clips 8865 to 8868.
