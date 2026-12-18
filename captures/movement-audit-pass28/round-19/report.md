# Movement audit pass 28 round 19 (TEST ONLY)

Fix commit: b25a3a64

Round 19: start rejects a root or torso that is not a BasePart with nil, no rig. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on stairs and flat ground: feet still plant; a decoy Folder rig is rejected without controls. Check planted feet in MP4 clips 8865 to 8868.
