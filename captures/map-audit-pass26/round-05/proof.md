# Map audit pass 26 round 05 (TEST ONLY)

- **Fault:** MineAir `MineAir.dust` calls CFrame.new on any point, ColorSequence.new on any tint and math.floor on any amount, so a bad dust call errors the mine effect.
- **Fix:** `MineAir.dust` now checks a finite Vector3 point, accepts only a Color3 tint and sanitizes amount to a finite number else 10.
- **Focused test:** `test_map_pass26_round5` failed first then 1 test OK; proof `captures/map-audit-pass26/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
