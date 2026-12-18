# Movement audit pass 26 round 07 (TEST ONLY)

Fix commit: 68193739

Round 07: FootIK.step sanitizes the stored sole before the planted recompute. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stairs: the 0.15 stud sole and planted hold are unchanged; probe a NaN stored sole on a planted foot and the target stays finite.
