# Movement audit pass 47 round 14 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 14: PlayerMoves.stepSprint - The vault start takes plan.dir or obstacle dir, but only checks type after; a non-table truthy plan.dir reaches math.abs(dir.x) and errors. PlayerMoves.stepSprint now resets a non-table vault dir to the default {x=0,z=-1} before the field guard and parkourVault copy. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
