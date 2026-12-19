# Movement audit pass 25 round 01 (TEST ONLY)

Fix commit: bcb28fed

Round 01: MovePose.alpha now rejects or clears non-finite ease seconds. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, turn, sprint, stop and FOV ease normally; pass NaN or inf as ease seconds via probe and the eased value holds instead of NaN.
