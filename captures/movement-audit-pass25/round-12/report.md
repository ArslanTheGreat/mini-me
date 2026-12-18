# Movement audit pass 25 round 12 (TEST ONLY)

Fix commit: 529fdddc

Round 12: StancePoseRunner.round2 now rejects or clears non-finite stance proof values. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone still publish crouch 3.56 and prone 1.20; a probe NaN value writes 0 instead of NaN.
