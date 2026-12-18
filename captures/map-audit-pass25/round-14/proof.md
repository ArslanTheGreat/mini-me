# Map audit pass 25 round 14 (TEST ONLY)

- **Fault:** Ore break: `OreBreak.clear` indexes `active` with a nil node and calls Destroy on a corrupted group, so a bad clear errors the slab cleanup.
- **Fix:** `OreBreak.clear` now returns for nil node and destroys only an Instance group with a parent.
- **Focused test:** `test_map_pass25_round14` failed first then 1 test OK; proof `captures/map-audit-pass25/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
