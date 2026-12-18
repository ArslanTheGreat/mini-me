# World audit pass 18 round 07 (TEST ONLY)

Fix commit: 111e91e44

Round 07: RusticLook.stair took fromCf, steps, rise, run and parent with no guard and assigned fields on a nil step, post or rail. RusticLook.stair returns 0 unless the inputs are valid and finite and parent is an Instance; checks each step, post and rail before assigning fields. Test `scripts/test/test_world_pass18_round07.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
