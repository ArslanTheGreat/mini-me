# Map audit pass 31 round 02 (TEST ONLY)

- **Fault:** FallSave.nearestSafeGround reads Magnitude on a bad or non-finite point or a non-Instance character, so bad input errors the safe-ground search.
- **Fix:** `FallSave.nearestSafeGround` now returns nil unless pos is a finite Vector3 and character is an Instance before the spot loop.
- **Focused test:** `test_map_pass31_round2` failed first then 1 test OK; proof `captures/map-audit-pass31/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
