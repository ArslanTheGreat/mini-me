# Movement audit pass 27 round 09 (TEST ONLY)

Fix commit: fd32c337

Round 09: MoveFeel.armFrame recaptures destroyed R6 shoulder joints. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arm swing after a respawn or rig rebuild: the shoulders still drive the arm lean; if a cached shoulder joint is destroyed, armFrame recaptures the new R6 joints.
