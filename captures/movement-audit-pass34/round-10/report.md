# Movement audit pass 34 round 10 (TEST ONLY)

Fix commit: 12116d9a

Round 10: FootIK.step - FootIK.step sanitizes a non-table state.filter. Fault: A string or number state.filter errored on FilterDescendantsInstances. Fix: step passes an empty table when state.filter is not a table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
