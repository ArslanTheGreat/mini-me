# Movement audit pass 29 round 12 (TEST ONLY)

Fix commit: 167a1e5b

Round 12: frame adds a math.abs(dt) == math.huge guard to the existing bad frame time check so it falls back to 1/60. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint on a normal Heartbeat: stride stays on the gait; an infinite dt probe falls back to 1/60. Check planted feet in clips 8865 to 8868.
