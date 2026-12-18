# Map audit pass 26 round 06 (TEST ONLY)

- **Fault:** MineAir `MineAir.hit` and `settle` accept non-finite points and non-Color3 tints, so a bad strike or settle errors the pooled slot.
- **Fix:** `MineAir.hit` and `settle` now return on a non-finite point and apply a tint only when it is a Color3.
- **Focused test:** `test_map_pass26_round6` failed first then 1 test OK; proof `captures/map-audit-pass26/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
