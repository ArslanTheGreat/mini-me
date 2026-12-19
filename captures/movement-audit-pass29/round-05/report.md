# Movement audit pass 29 round 05 (TEST ONLY)

Fix commit: 9cf327e7

Round 05: upgradePose resets a non-finite amount to 1, speed to 0 and lat to 0 after clamping. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stop settle: hip and arm swing settle smoothly; corrupted settle/speed/lat keeps a valid pose. Check knee lift and stride in clips 8865 to 8868.
