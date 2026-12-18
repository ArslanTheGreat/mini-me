# Movement audit pass 48 round 12 (TEST ONLY)

Fix commit: 62bea8f1d

Round 12: Landing.client - Landing.client CharacterAdded callback called char:WaitForChild without checking char was an Instance; a bad character argument errored. Landing.client now returns from the CharacterAdded callback when char is not an Instance before WaitForChild. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
