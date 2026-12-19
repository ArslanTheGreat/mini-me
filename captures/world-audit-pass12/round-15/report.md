# World audit pass 12 round 15 (TEST ONLY)

Fix commit: 2be74ecb

Round 15: TravelDoors sourceId checks type before tonumber. sourceId called tonumber directly while safeTonumber checked the type first, so a table or boolean teleport source value could error the arrival read. The fix is: return 0 for any non-number, non-string value before tonumber, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
