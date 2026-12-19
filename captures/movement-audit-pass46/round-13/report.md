# Movement audit pass 46 round 13 (TEST ONLY)

Fix commit: 24fb516fd

Round 13: StancePoseRunner.readStance - StancePoseRunner.readStance reads character:GetAttribute on a non-Instance character; it now returns stand when typeof(character) is not Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
