# Movement audit pass 48 round 10 (TEST ONLY)

Fix commit: 62bea8f1d

Round 10: Landing.start watch - Landing.start local watch(char) called detach and char:WaitForChild without checking char was an Instance; a non-Instance CharacterAdded argument errored. Landing.start watch now returns before detach and WaitForChild when char is not an Instance. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
