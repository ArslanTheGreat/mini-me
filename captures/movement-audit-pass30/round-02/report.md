# Movement audit pass 30 round 02 (TEST ONLY)

Fix commit: 8eb45b4f

Round 02: MovePose.travelAxis scales by the larger component before the magnitude so a huge finite along or lateral value still returns a unit axis. Fault: a huge finite along value overflowed f*f + r*r and returned a zero axis. Fix: travelAxis normalizes by max(|f|, |r|) before the magnitude and divides both components. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint on the travel line; a huge finite axis probe returns unit forward. Check stride and planted feet in clips 8865 to 8868.
