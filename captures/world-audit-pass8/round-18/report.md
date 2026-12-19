# World audit pass 8 round 18 (TEST ONLY)

Fix commit: 74bb933c

Round 18: TravelDoors.joinSource accepted NaN and infinite values from tele.from and SourcePlaceId and stored them in BETA_ArrivalFrom. Added the finite guard after each parse with a fallback of 0. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk through a travel door to a map and back; the arrival point is in front of the doors and BETA_ArrivalFrom reads a real place id.
