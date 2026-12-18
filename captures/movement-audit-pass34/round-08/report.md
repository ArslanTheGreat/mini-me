# Movement audit pass 34 round 08 (TEST ONLY)

Fix commit: 12116d9a

Round 08: FootIK.step - FootIK.step requires BasePart root, foot and torso. Fault: A Folder rig part passed the Parent check and errored on Position. Fix: step requires root, foot and torso to be BaseParts before reading positions. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
