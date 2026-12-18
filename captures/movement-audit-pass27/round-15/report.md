# Movement audit pass 27 round 15 (TEST ONLY)

Fix commit: a2be7352

Round 15: Locomotion.pick reads seated and PlatformStand bodies as idle. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sit in a seat or stand on a moving platform and release the stick: HG_MoveState reads idle instead of walk or run; normal walking and sprinting are unchanged.
