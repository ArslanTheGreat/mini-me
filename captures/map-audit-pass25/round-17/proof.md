# Map audit pass 25 round 17 (TEST ONLY)

- **Fault:** Village cavern: `VillageCavern.lightSeams` calls GetDescendants on every parent in the list without an Instance check, so a bad holder errors the seam lamp pass.
- **Fix:** Both `VillageCavern` copies now check each parent is an Instance before the descendant loop.
- **Focused test:** `test_map_pass25_round17` failed first then 1 test OK; proof `captures/map-audit-pass25/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
