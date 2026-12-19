# Map audit pass 35 round 15 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.placeOnArrival reads player.Name and player attributes without a player check, so a non-Instance player errors the arrival.
- **Fix:** `TravelDoors.placeOnArrival` now returns false unless player is an Instance; the existing char and layout guards stay before `char:FindFirstChild`.
- **Focused test:** `test_map_pass35_round15` failed first then 1 test OK; proof `captures/map-audit-pass35/round-15/proof.md`.
- **World pass 16 fold:** World pass 16 round 16 folded into this combined pass 35 round 15.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
