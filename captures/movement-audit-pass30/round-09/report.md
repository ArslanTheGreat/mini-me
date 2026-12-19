# Movement audit pass 30 round 09 (TEST ONLY)

Fix commit: c25cd89b

Round 09: Locomotion.pick clears a non-number, NaN or infinite MoveDirection or velocity magnitude to 0 before the moving compare. Fault: an infinite velocity magnitude made a still or corrupt body read as walk or run. Fix: pick computes moveMag and velMag with type and finite guards before the moving compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Stand and walk; a corrupt infinite velocity read stays idle. Check lean and stride in clips 8865 to 8868.
