# Movement audit pass 46 round 02 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 02: Parkour.step - Parkour.step treats a truthy non-boolean input.dive as a roll request; it now resets non-boolean dive to false before the slide-to-roll branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
