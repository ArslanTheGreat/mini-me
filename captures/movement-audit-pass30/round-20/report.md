# Movement audit pass 30 round 20 (TEST ONLY)

Fix commit: 3aee71c4

Round 20: Parkour.step rebuilds a missing or non-table state.cooldown before the cooldown decrement loop. Fault: a number or string state.cooldown errored on the cooldown loop index. Fix: step checks type(state.cooldown) ~= table and sets it to an empty table before the loop. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Slide, roll, vault and dash; a corrupt cooldown table recovers to empty. Check reversal and dash in clips 8865 to 8868.
