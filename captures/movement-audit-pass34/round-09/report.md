# Movement audit pass 34 round 09 (TEST ONLY)

Fix commit: 12116d9a

Round 09: FootIK.planted - FootIK.planted treats a non-boolean airborne flag as airborne. Fault: A nil or string airborne flag was not normalized and could plant the foot. Fix: planted sets a non-boolean airborne flag to true before the return compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
