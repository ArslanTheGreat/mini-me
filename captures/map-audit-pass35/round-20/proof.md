# Map audit pass 35 round 20 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.travel accepts a bad player or door and reaches the save and attempt path, so bad input errors a travel start.
- **Fix:** `TravelDoors.travel` now returns unless player is an Instance and door is a table before reading the cooldown.
- **Focused test:** `test_map_pass35_round20` failed first then 1 test OK; proof `captures/map-audit-pass35/round-20/proof.md`.
- **World pass 16 fold:** Extra combined map/world round beyond the world pass 16 fold.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
