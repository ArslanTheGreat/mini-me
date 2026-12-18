# Map audit pass 31 round 09 (TEST ONLY)

- **Fault:** CreatureShells.ownedByPlayer gets a player from a non-Instance model, so a bad model errors the ownership check.
- **Fix:** `CreatureShells.ownedByPlayer` now returns false unless model is an Instance before the player lookup.
- **Focused test:** `test_map_pass31_round9` failed first then 1 test OK; proof `captures/map-audit-pass31/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
