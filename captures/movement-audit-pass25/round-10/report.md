# Movement audit pass 25 round 10 (TEST ONLY)

Fix commit: 529fdddc

Round 10: FootIK.step now rejects or clears non-finite or negative dt on the fade. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Step onto and off stairs: the 0.12 s weight fade is unchanged; probe NaN or negative dt holds the weight.
