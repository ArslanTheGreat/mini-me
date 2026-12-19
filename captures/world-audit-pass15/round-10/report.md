# World audit pass 15 round 10 (TEST ONLY)

Fix commit: ca44a866

Round 10: Landing.countDeath player Instance. CountDeath called profile(player) and player:SetAttribute with no Instance check, so a nil or malformed player errored the death count instead of returning 0. CountDeath now returns 0 unless player is an Instance before reading the profile. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
