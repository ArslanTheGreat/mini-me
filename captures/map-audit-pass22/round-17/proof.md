# Map audit pass 22 round 17 (TEST ONLY)

- **Fault:** Ore damage: `HG_OreDamage.dropChunk` casts rubble with a ray that ignores neither water nor non-colliding trim, so rubble lands on water or in air instead of the floor.
- **Fix:** `HG_OreDamage.dropChunk` now sets `ray.IgnoreWater = true` and `ray.RespectCanCollide = true`.
- **Focused test:** `test_map_pass22_round17` failed first then 1 test OK; proof `captures/map-audit-pass22/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
