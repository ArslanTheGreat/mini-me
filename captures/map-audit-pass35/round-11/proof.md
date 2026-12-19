# Map audit pass 35 round 11 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors._corral creates a Part and writes properties from bad input, so a bad parent or field errors the door build.
- **Fix:** `TravelDoors._corral` now returns nil unless parent is an Instance, name is a string, size and at are Vector3, colour is Color3 and material is an EnumItem.
- **Focused test:** `test_map_pass35_round11` failed first then 1 test OK; proof `captures/map-audit-pass35/round-11/proof.md`.
- **World pass 16 fold:** World pass 16 round 12 folded into this combined pass 35 round 11.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
