# Map audit pass 35 round 17 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.succeed reads tokens and writes attributes for a bad player or door, so bad input errors the success path.
- **Fix:** `TravelDoors.succeed` now returns unless player is an Instance and door is a table before reading the token.
- **Focused test:** `test_map_pass35_round17` failed first then 1 test OK; proof `captures/map-audit-pass35/round-17/proof.md`.
- **World pass 16 fold:** World pass 16 round 18 folded into this combined pass 35 round 17.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
