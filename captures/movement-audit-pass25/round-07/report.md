# Movement audit pass 25 round 07 (TEST ONLY)

Fix commit: 529fdddc

Round 07: MoveFeel.clipPitch now rejects or clears non-finite shoulder Transform. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arm swing still tracks the clip pitch; a probe NaN Transform gives clip pitch 0 and no NaN C0.
