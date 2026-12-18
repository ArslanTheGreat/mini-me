# Movement audit pass 32 round 09 (TEST ONLY)

Fix commit: b66be9c7

Round 09: StancePose.normalize - StancePose.normalize trims whitespace before lowercasing. Fault: A padded stance name from a direct caller fell back to stand. Fix: normalize matches and trims the padded name before the stance test. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone with a padded HG_Stance value; the stance reads crouch or prone. Check crouch and knee lift in clips 8865 to 8868.
