# Map audit pass 34 round 02 (TEST ONLY)

- **Fault:** RusticForms.part writes part properties from a bad name, CFrame, size, colour, material or parent, so bad input errors tree building.
- **Fix:** `RusticForms.part` now returns nil unless name, cf, size, colour, material and parent have valid types before creating the part.
- **Focused test:** `test_map_pass34_round2` failed first then 1 test OK; proof `captures/map-audit-pass34/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
