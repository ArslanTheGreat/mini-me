# Map audit pass 26 round 19 (TEST ONLY)

- **Fault:** VaultDress vault floor raycast uses no params, so the decorative non-colliding worn floor or water can answer instead of the vault floor.
- **Fix:** `VaultDress` now rays with floorParams: RespectCanCollide, IgnoreWater and excludes its own `folder`.
- **Focused test:** `test_map_pass26_round19` failed first then 1 test OK; proof `captures/map-audit-pass26/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
