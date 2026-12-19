# Movement audit pass 28 round 08 (TEST ONLY)

Fix commit: fc93737e

Round 08: requestStance, stepSprint and cycleStance lower and trim the name with string.match before lookup. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Press C to cycle stand, crouch and prone and use the HUD stance button: a padded stance request still lands on the right stance. Check planted feet in crouch in MP4 clips 8865 to 8868.
