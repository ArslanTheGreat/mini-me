# World audit pass 18 round 11 (TEST ONLY)

Fix commit: 111e91e44

Round 11: Clutter.clusterOn guarded fn and pos but passed any face straight into math.rad, so a non-number face errored the cluster. Clutter.clusterOn also requires face to be a finite number before the cluster runs. Test `scripts/test/test_world_pass18_round11.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
