# Movement audit pass 26 round 03 (TEST ONLY)

Fix commit: 3dd75167

Round 03: MoveClip.swingAt rejects non-finite phase. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint: the swing peaks and the 5 percent overshoot are unchanged; probe NaN or inf phase and swing reads 0 instead of NaN.
