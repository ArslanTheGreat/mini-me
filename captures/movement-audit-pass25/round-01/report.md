# Movement audit pass 25 round 01 (TEST ONLY)

Fix commit: bcb28fed

MovePose.alpha returns 0 for non-finite ease seconds instead of NaN. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save or publish.
