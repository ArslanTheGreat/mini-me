# Movement audit pass 27 round 01 (TEST ONLY)

Fix commit: 9203709b

Round 01: MovePose.tuckAt now rejects a non-number, NaN or infinite elapsed time before the 0.20 s tuck window compare, so a bad timestamp returns zero tuck instead of erroring or poisoning the 65 degree hip tuck. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Double jump in air: the 0.20 s tuck still peaks at 0.10 s (65 degree hips, 6 degree torso); pass NaN, inf or a non-number elapsed through a probe and the tuck reads 0.
