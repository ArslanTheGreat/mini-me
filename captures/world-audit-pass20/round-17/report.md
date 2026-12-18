# World audit pass 20 round 17 (TEST ONLY)

Fix commit: 7eed7c328

Round 17: CreatureLife.prepareRig called FindFirstChildOfClass straight off any model, so a non-Instance model errored the rig prep. CreatureLife.prepareRig returns nil unless model is an Instance. Test `scripts/test/test_world_pass20_round17.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 20 check in Studio Play on TahaLaptop.
