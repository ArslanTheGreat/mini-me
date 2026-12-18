# Map audit pass 31 round 01 (TEST ONLY)

- **Fault:** FallSave.hasGround overlaps on a non-CFrame or non-Instance character, so a bad input errors the ground band check.
- **Fix:** `FallSave.hasGround` now returns false unless cf is a CFrame and character is an Instance before the overlap filter and box query.
- **Focused test:** `test_map_pass31_round1` failed first then 1 test OK; proof `captures/map-audit-pass31/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
