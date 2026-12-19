# Map audit pass 23 round 17 (TEST ONLY)

- **Fault:** Ore break: `OreBreak.bodyOf` and `OreBreak.cut` call `node:FindFirstChild` without checking the node is an Instance, so a nil or bad node errors the break.
- **Fix:** `bodyOf` and `OreBreak.cut` now return nil when `typeof(node) ~= "Instance"`.
- **Focused test:** `test_map_pass23_round17` failed first then 1 test OK; proof `captures/map-audit-pass23/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
