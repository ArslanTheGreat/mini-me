# Movement audit pass 43 round 03 (TEST ONLY)

Fix commit: 44971f97

Round 03: Locomotion.pick WalkSpeed guard. Locomotion.pick sanitizes WalkSpeed before the sprint comparison. Fault: A string WalkSpeed or non-finite WalkSpeed reached the sprint threshold compare in pick; pick now normalizes WalkSpeed with a finite type guard before the compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; pick reads bad WalkSpeed as 0 and chooses walk instead of run. Check in clips 8865 to 8868.
