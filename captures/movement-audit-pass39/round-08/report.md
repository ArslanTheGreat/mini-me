# Movement audit pass 39 round 08 (TEST ONLY)

Fix commit: ed7597ed7

Round 08: Parkour.step - Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
