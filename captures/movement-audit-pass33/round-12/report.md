# Movement audit pass 33 round 12 (TEST ONLY)

Fix commit: 72afa170

Round 12: Landing.flash reads numeric string Health values and rejects table, boolean or non-finite before/after safely. Fault: landing.flash reads numeric string Health values and rejects table, boolean or non-finite before/after safely. Fix: landing.flash reads numeric string Health values and rejects table, boolean or non-finite before/after safely. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Take a heavy landing hit; the light health flash appears only for a real Health drop and never shakes the screen. Check in clips 8865 to 8868.
