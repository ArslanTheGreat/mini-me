# Movement audit pass 28 round 01 (TEST ONLY)

Fix commit: 48504ef2

Round 01: leanFor normalizes a non-number speed to nil before the existing numeric and NaN guard, so it returns the walk lean. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint with the turn lean: the travel pitch stays 3 at a walk and 8 at a sprint; a bad speed probe returns the walk lean. Check the lean into turn in MP4 clips 8865 to 8868.
