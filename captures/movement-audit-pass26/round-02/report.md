# Movement audit pass 26 round 02 (TEST ONLY)

Fix commit: 3dd75167

Round 02: MoveClip.warpPhase rejects non-finite phase. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint: the 0.029 phase warp at contact and full stride is unchanged; probe NaN or inf phase and warp reads 0 instead of NaN.
