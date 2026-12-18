# World audit pass 23 round 08 (TEST ONLY)

Fix commit: d2344b5e1

Round 08: RusticLook.strap accepted a non-finite CFrame, so an iron strap was built at a bad position. Now also rejects a CFrame whose position is not finite. Test `scripts/test/test_world_pass23_round08.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 23 check in Studio Play on TahaLaptop.
