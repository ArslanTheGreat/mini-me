# World audit pass 18 round 04 (TEST ONLY)

Fix commit: 111e91e44

Round 04: RusticForms.hide checked only Instance, so a Folder or other non-BasePart Instance errored at part.Transparency. RusticForms.hide rejects a non-Instance or non-BasePart part before hiding it. Test `scripts/test/test_world_pass18_round04.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
