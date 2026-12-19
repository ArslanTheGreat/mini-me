# Map audit pass 35 round 09 / world pass 16 folded (TEST ONLY)

- **Fault:** DeepWell.part creates a Part and writes properties from bad input, so a bad parent or part field errors the portal build.
- **Fix:** `DeepWell.part` now returns nil unless parent is an Instance, name is a string, size is Vector3, cf is CFrame, color is Color3, material is an EnumItem and extra is nil or a table.
- **Focused test:** `test_map_pass35_round9` failed first then 1 test OK; proof `captures/map-audit-pass35/round-09/proof.md`.
- **World pass 16 fold:** World pass 16 round 10 folded into this combined pass 35 round 9.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
