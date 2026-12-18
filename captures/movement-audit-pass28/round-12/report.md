# Movement audit pass 28 round 12 (TEST ONLY)

Fix commit: ff9ecbc7

Round 12: step checks the horizontal magnitude speed for non-number, NaN and infinity and sets it to 0 before canStep. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint on ground: step sounds and dust keep the same cadence; a bad velocity probe counts as still. Check stride and planted feet in MP4 clips 8865 to 8868.
