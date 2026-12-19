# Movement audit pass 27 round 06 (TEST ONLY)

Fix commit: db65dac9

Round 06: MoveClip.warpPhase reduces a huge finite phase before the sine. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and run stride: the 0.029 warp still advances the same stride; feed a huge phase from a probe and the warp returns a finite phase offset.
