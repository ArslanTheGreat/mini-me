# Movement audit pass 26 round 04 (TEST ONLY)

Fix commit: af73c619

Round 04: MoveStride.publish rejects non-finite active proof values. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint: HG_StridePhase, Separation, Cadence and Speed read the same rounded values; probe NaN or inf and each attribute reads 0 instead of NaN.
