# World audit pass 8 round 10 (TEST ONLY)

Fix commit: 40ee274e

Round 10: Restored non-finite guards in SeamWalk: clearance returned math.huge for NaN/infinite positions, next accepted a NaN/infinite step and returned NaN coordinates, pullOut walked NaN rings from a non-finite start. Added early guards returning 0, hold at start, and the home point. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk along the seam floor and confirm creatures stay clear of seams with no NaN positions in Output.
