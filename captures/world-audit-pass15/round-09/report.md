# World audit pass 15 round 09 (TEST ONLY)

Fix commit: ca44a866

Round 09: Landing.client player Instance. Client read player.Character with no Instance check, so a nil or malformed player errored the client flash wiring instead of returning. Client now returns nil and no player unless player is an Instance before reading Character. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
