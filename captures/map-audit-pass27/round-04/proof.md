# Map audit pass 27 round 04 (TEST ONLY)

- **Fault:** VaultSurfaces.inVault reads X/Y/Z on a non-Vector3 point, so a bad vault surface query errors the dress pass.
- **Fix:** `VaultSurfaces.inVault` now returns false unless the point is a Vector3.
- **Focused test:** `test_map_pass27_round4` failed first then 1 test OK; proof `captures/map-audit-pass27/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
