# Movement audit pass 26 round 08 (TEST ONLY)

Fix commit: e72841f8

Round 08: StancePoseRunner.capture rejects a non-finite HipHeight. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone still lower the body to 3.56 and 1.20; probe a NaN or infinite HipHeight and capture refuses with no stance pose applied.
