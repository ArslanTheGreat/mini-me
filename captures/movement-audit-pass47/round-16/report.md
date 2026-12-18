# Movement audit pass 47 round 16 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 16: StancePoseRunner.publish - StancePoseRunner.publish reads entry.character before any type check; a nil, number or string entry errors on the attribute write path. StancePoseRunner.publish now returns when type(entry) is not table before reading entry.character. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
