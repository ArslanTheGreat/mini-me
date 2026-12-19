# World audit pass 15 round 16 (TEST ONLY)

Fix commit: ca44a866

Round 16: PhotoModeClient.show saved distance enum. Show assigned record.distance straight to DisplayDistanceType, so a malformed saved distance errored the restore pass instead of restoring None. Show now replaces a non-EnumItem record.distance with None before assigning DisplayDistanceType. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
