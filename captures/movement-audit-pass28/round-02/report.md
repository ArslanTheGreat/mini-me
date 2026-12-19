# Movement audit pass 28 round 02 (TEST ONLY)

Fix commit: b19b5005

Round 02: ease normalizes current and target with tonumber and resets a non-finite current to 0 and target to current before the blend. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, crouch and prone transitions: each pose settles smoothly; a bad ease probe keeps the last good value instead of NaN. Check stride and lean easing in MP4 clips 8865 to 8868.
