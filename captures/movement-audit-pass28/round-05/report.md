# Movement audit pass 28 round 05 (TEST ONLY)

Fix commit: 97049dad

Round 05: capture rejects root or torso that is not a BasePart with the same nil return as a missing part. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Stock R6 character walks and sprints: stride still drives both hips; a decoy Folder named Torso is ignored. Check stride and planted feet in MP4 clips 8865 to 8868.
