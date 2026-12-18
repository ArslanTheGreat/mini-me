# Movement audit pass 48 round 01 (TEST ONLY)

Fix commit: 81e91b44a

Round 01: StancePoseRunner.applyPose - StancePoseRunner.applyPose indexed entry.joints and entry.baseC0 without checking entry or its tables; a nil, number or partial table entry errored before the row guard finished. StancePoseRunner.applyPose now returns after the row guard unless entry, entry.joints, entry.baseC0 and entry.wrote are tables. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
