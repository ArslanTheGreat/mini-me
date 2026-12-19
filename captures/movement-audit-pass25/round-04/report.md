# Movement audit pass 25 round 04 (TEST ONLY)

Fix commit: 529fdddc

Round 04: MoveClip.sideAngle now rejects or clears non-finite lateral and speed. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe at walk and sprint: hip Z still reads +18 at full sprint strafe; probe NaN lat or speed gives 0.
