# Movement audit pass 27 round 19 (TEST ONLY)

Fix commit: b2af9566

Round 19: Parkour.step trims whitespace around the stance name. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Press C to crouch or Z to go prone: the stance attribute still switches; a padded stance string from a probe is accepted instead of ignored.
