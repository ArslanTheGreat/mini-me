# Movement audit pass 26 round 17 (TEST ONLY)

Fix commit: 2c611b78

Round 17: MovePoseRunner.flatYaw rejects non-finite camera vectors. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Look straight down or up: the flat heading still follows the screen-up axis; probe NaN or infinite camera vectors and the yaw reads the fallback.
