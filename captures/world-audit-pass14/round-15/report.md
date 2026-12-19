# World audit pass 14 round 15 (TEST ONLY)

Fix commit: 0529926a

Round 15: Claim.collect guards player and plot types. collect read plot.owner and player.UserId straight away, so a nil player or malformed plot errored the public collect call. collect now returns false unless player is an Instance and plot is a table before the owner check, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
