# Movement audit pass 48 round 02 (TEST ONLY)

Fix commit: 81e91b44a

Round 02: StancePoseRunner.restorePose - StancePoseRunner.restorePose looped pairs(entry.wrote) and indexed entry.joints and entry.baseC0 without checking those fields were tables; a partial entry errored during restore. StancePoseRunner.restorePose now resets wrote, active and stance and returns before pairs when wrote, joints or baseC0 is not a table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
