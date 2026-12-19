# Movement audit pass 44 round 08 (TEST ONLY)

Fix commit: e0c6338a5

Round 08: MoveFeel.forgetCharacter - MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
