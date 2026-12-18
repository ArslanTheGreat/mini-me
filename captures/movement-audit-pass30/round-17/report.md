# Movement audit pass 30 round 17 (TEST ONLY)

Fix commit: 3aee71c4

Round 17: FootDust.step treats an infinite dt as a bad frame time and sets it to 0 before updateChunks and the gait phase. Fault: an infinite dt made the footstep phase NaN and advanced chunks by an infinite age. Fix: step adds math.abs(dt) == math.huge to the bad frame time guard. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint on Heartbeat; an infinite dt probe holds the phase. Check planted feet and stride in clips 8865 to 8868.
