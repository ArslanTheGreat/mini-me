# Movement audit pass 31 round 12 (TEST ONLY)

Fix commit: eaffcced

Round 12: Parkour.unit scales huge finite components. Fault: A huge finite x or z overflowed x*x and returned a zero direction instead of a unit one. Fix: unit divides both components by max(|x|, |z|) before the magnitude and returns the unit pair. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Move, climb and vault along the stick; a huge stick probe still reads a unit direction. Check stride and planted feet in clips 8865 to 8868.
