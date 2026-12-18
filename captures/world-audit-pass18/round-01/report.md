# World audit pass 18 round 01 (TEST ONLY)

Fix commit: 111e91e44

Round 01: RusticFinish.part validated name, cf, size, colour and material but not folder, so a nil or non-Instance folder errored when parenting the part. RusticFinish.part also requires folder to be an Instance before creating the part; returns nil. Test `scripts/test/test_world_pass18_round01.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
