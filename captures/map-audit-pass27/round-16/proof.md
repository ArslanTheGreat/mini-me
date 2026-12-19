# Map audit pass 27 round 16 (TEST ONLY)

- **Fault:** RusticForms.occupied reads Position on a non-BasePart tree trunk, so a bad trunk child errors the occupied check.
- **Fix:** `RusticForms.occupied` now collects only tree trunks that are BaseParts.
- **Focused test:** `test_map_pass27_round16` failed first then 1 test OK; proof `captures/map-audit-pass27/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
