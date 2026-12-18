# Movement audit pass 29 round 03 (TEST ONLY)

Fix commit: eb5fcc77

Round 03: cadenceFor clears a non-finite speed to 0 after tonumber so the division returns a finite zero cadence. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint: cadence reads 4.41 and 5.18 cycles a second; a bad speed probe reads zero. Check stride and planted feet in clips 8865 to 8868.
