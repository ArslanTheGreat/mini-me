# Movement audit pass 29 round 10 (TEST ONLY)

Fix commit: 9cf327e7

Round 10: seconds reads state.value only from a table, clears non-finite values to 0, then multiplies by sprintSeconds. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint bar readout: a corrupt value reads zero seconds instead of NaN. Check sprint in clips 8865 to 8868.
