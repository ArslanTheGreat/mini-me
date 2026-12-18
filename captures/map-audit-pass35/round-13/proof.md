# Map audit pass 35 round 13 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.buildDoor calls FindFirstChild with a bad holder or door, so bad input errors the door build.
- **Fix:** `TravelDoors.buildDoor` now returns nil unless holder is an Instance, door is a table with a string key, and index and yaw are finite numbers.
- **Focused test:** `test_map_pass35_round13` failed first then 1 test OK; proof `captures/map-audit-pass35/round-13/proof.md`.
- **World pass 16 fold:** World pass 16 round 14 folded into this combined pass 35 round 13.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
