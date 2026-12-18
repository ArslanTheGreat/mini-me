# Movement audit pass 34 round 07 (TEST ONLY)

Fix commit: 12116d9a

Round 07: Parkour.step - Parkour.step returns an off plan for a non-table state. Fault: A non-table state errored on state.mode before any field guard. Fix: step returns an off plan with the walk speed and grounded jump flag for a non-table state. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
