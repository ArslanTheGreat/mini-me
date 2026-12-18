# Movement audit pass 28 round 09 (TEST ONLY)

Fix commit: 9f3dac1e

Round 09: canClimb reads wall.normal, rejects a non-table, rejects non-finite components and rejects a zero-length vector before the tilt check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk into a plain wall and climb: a real wall still climbs; a probe with no normal or a zero normal does not. Check knee lift and lean into turn in MP4 clips 8865 to 8868.
