# Movement audit pass 39 round 07 (TEST ONLY)

Fix commit: ed7597ed7

Round 07: Parkour.step - Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before the vault plan returns it. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
