# Movement audit pass 47 round 08 (TEST ONLY)

Fix commit: db38eaebb

Round 08: Locomotion.report - Locomotion.report checks only that humanoid is truthy before reading WalkSpeed; a non-Instance value from a stale build errors in the report. Locomotion.report now returns when typeof(humanoid) is not Instance before reading WalkSpeed or JumpPower. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
