# Map audit pass 23 round 19 (TEST ONLY)

- **Fault:** Ore break: `OreBreak.cut` casts rubble with a ray that ignores neither water nor non-colliding trim, so broken slabs land in air or water.
- **Fix:** `OreBreak.cut` ray params now set `IgnoreWater = true` and `RespectCanCollide = true`.
- **Focused test:** `test_map_pass23_round19` failed first then 1 test OK; proof `captures/map-audit-pass23/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
