# Movement audit pass 31 round 11 (TEST ONLY)

Fix commit: eaffcced

Round 11: Parkour.step resets corrupted mode. Fault: A corrupted mode fell through every branch and returned a plan with an unknown mode. Fix: step checks type and table.find(Parkour.MODES) and the off mode before the mode transitions, resetting to ground. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, vault and dash; a corrupt mode probe returns ground. Check stride and reversal in clips 8865 to 8868.
