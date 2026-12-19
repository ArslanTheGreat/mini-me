# Movement audit pass 27 round 13 (TEST ONLY)

Fix commit: 058f2b8a

Round 13: StancePoseRunner.publish sanitizes non-finite HipHeight. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone in place: HipHeight still publishes the posed value; probe a NaN or infinite HipHeight and the signature and HG_StancePoseHipHeight stay finite.
