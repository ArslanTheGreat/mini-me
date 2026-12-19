# Movement audit pass 46 round 06 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 06: FootIK.stop - FootIK.stop indexes states[character] with a non-Instance character; it now returns false when typeof(character) is not Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
