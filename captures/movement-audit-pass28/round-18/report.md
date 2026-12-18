# Movement audit pass 28 round 18 (TEST ONLY)

Fix commit: 6d59b2c2

Round 18: readStance trims raw attribute text with string.match before StancePose.normalize. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Set HG_Stance on the character or player to crouch and prone: the stance applies; a padded value still applies. Check planted feet and knee lift in MP4 clips 8865 to 8868.
