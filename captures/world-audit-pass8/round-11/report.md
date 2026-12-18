# World audit pass 8 round 11 (TEST ONLY)

Fix commit: 137ad019

Round 11: AreaLight Light.check cast a bare floor ray that could hit its own rig parts or mist slabs and counted water or non-colliding hits. Added RaycastParams excluding the rig folder with RespectCanCollide and IgnoreWater. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run the server and check the Output rig check line; no rig light is reported WRONG and the seam floor keeps its glow.
