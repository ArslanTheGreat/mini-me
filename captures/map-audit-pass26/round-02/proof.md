# Map audit pass 26 round 02 (TEST ONLY)

- **Fault:** SeamRush `tierById` loops raw `cavernTiers or {}` and indexes each entry, so a bad cavern list errors rush spot picking.
- **Fix:** `tierById` now returns nil unless `cavernTiers` is a table and accepts only table entries with a matching id.
- **Focused test:** `test_map_pass26_round2` failed first then 1 test OK; proof `captures/map-audit-pass26/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
