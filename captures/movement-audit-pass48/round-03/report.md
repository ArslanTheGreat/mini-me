# Movement audit pass 48 round 03 (TEST ONLY)

Fix commit: 81e91b44a

Round 03: StancePoseRunner.publish - StancePoseRunner.publish read entry.character and wrote attributes through character:SetAttribute without checking character was an Instance; a partial or corrupt entry errored on publish. StancePoseRunner.publish now returns before metrics and attribute writes when entry.character is not an Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
