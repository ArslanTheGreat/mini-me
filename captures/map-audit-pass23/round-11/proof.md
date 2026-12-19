# Map audit pass 23 round 11 (TEST ONLY)

- **Fault:** Deep Well profile push: `DeepWell.push` builds the `DW_Collection` attribute from raw `p.collection[girl.id]`, so a corrupt profile errors the push and skips attributes.
- **Fix:** Both `DeepWell` copies now read `collection` only when `p.collection` is a table, else an empty table.
- **Focused test:** `test_map_pass23_round11` failed first then 1 test OK; proof `captures/map-audit-pass23/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
