# Movement audit pass 25 round 02 (TEST ONLY)

Fix commit: 529fdddc

Round 02: MoveClip.settleScale now rejects or clears non-finite stop-settle time. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Stop from walk and sprint: the 0.20 s settle still eases to rest; a probe NaN or inf t reads scale 0.
