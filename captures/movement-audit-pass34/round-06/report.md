# Movement audit pass 34 round 06 (TEST ONLY)

Fix commit: 12116d9a

Round 06: Parkour.step - Parkour.step replaces a non-table input with an empty table. Fault: A number, string or boolean input errored on input.sprint before the field guards. Fix: step replaces a non-table input with an empty table before reading input fields. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
