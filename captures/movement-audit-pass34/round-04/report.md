# Movement audit pass 34 round 04 (TEST ONLY)

Fix commit: 58c86248

Round 04: SprintStamina.spend - SprintStamina.spend clamps a stored state.value above 1 to 1. Fault: A stored value above full kept the bar above 100% while a held action drained. Fix: spend clamps state.value above 1 to 1 before the drain branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
