# Movement audit pass 30 round 13 (TEST ONLY)

Fix commit: 3aee71c4

Round 13: Parkour.canVault rejects a NaN or infinite distance, height or clear before its bounds. Fault: NaN distance, height or clear passed every comparison and accepted a corrupt obstacle. Fix: canVault adds non-finite checks to distance and height and clears a non-finite clear to 0. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Vault low obstacles; a corrupt obstacle is refused. Check knee lift and reversal in clips 8865 to 8868.
