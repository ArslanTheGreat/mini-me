# Movement audit pass 44 round 18 (TEST ONLY)

Fix commit: e0c6338a5

Round 18: Locomotion._play - Locomotion._play normalizes a non-string name to idle before publishing. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
