# Movement audit pass 27 round 21 (TEST ONLY)

Fix commit: 83a878ed

Round 21: FootDust.landingSurface sets RespectCanCollide and IgnoreWater. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land from a jump on flat ground, stairs or a platform: the landing dust uses the same collidable non-water surface as the foot IK; verify water or non-collidable parts are ignored by the landing probe.
