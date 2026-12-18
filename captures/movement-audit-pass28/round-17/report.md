# Movement audit pass 28 round 17 (TEST ONLY)

Fix commit: 240b0b44

Round 17: frame builds a staleRig check for the live Humanoid, root and hip joints, restores the old pose and captures the new rig. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone after a respawn or rig rebuild: the stance pose still drives the new hips. Check planted feet and lean in crouch in MP4 clips 8865 to 8868.
