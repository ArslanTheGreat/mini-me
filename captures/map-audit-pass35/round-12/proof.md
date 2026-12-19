# Map audit pass 35 round 12 / world pass 16 folded (TEST ONLY)

- **Fault:** TravelDoors.piece calls FindFirstChild with a bad model or name, so bad input errors the door part step.
- **Fix:** `TravelDoors.piece` now returns nil unless model is an Instance, name is a string, size is Vector3, at is CFrame, colour is Color3 and material is an EnumItem.
- **Focused test:** `test_map_pass35_round12` failed first then 1 test OK; proof `captures/map-audit-pass35/round-12/proof.md`.
- **World pass 16 fold:** World pass 16 round 13 folded into this combined pass 35 round 12.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
