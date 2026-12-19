# World audit pass 14 round 03 (TEST ONLY)

Fix commit: 2304e10e

Round 03: SprintBar MAX_SECONDS sanitizes stored config value. MAX_SECONDS read SprintStamina.CONFIG.sprintSeconds straight away, so a missing config or a non-finite value made math.clamp fail in the bar update. MAX_SECONDS now requires a finite positive number from the config, else 8.0, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
