# Movement audit pass 47 round 09 (TEST ONLY)

Fix commit: db38eaebb

Round 09: Locomotion.pick - Locomotion.pick checks only that humanoid is truthy before humanoid:GetState(); a non-Instance value errors instead of returning idle. Locomotion.pick now returns idle when typeof(humanoid) is not Instance before calling GetState. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
