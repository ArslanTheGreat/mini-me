# Map audit pass 30 round 15 (TEST ONLY)

- **Fault:** ItemVisuals.meshPart clones under a non-Instance parent and reads a bad name or non-table item, so bad input errors the mesh build.
- **Fix:** `ItemVisuals.meshPart` now returns nil unless parent is an Instance, name is a string and item is a table.
- **Focused test:** `test_map_pass30_round15` failed first then 1 test OK; proof `captures/map-audit-pass30/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
