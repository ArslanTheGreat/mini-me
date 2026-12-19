# Movement audit pass 39 round 13 (TEST ONLY)

Fix commit: 761efb719

Round 13: FootIK.step - FootIK.step refuses a non-finite root or foot position before the raycast origin. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
