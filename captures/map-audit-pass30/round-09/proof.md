# Map audit pass 30 round 09 (TEST ONLY)

- **Fault:** BibleSweep.isCharacter calls FindFirstAncestorOfClass on a non-Instance, so a bad value errors the character check.
- **Fix:** `BibleSweep.isCharacter` now returns false unless d is an Instance before the ancestor lookup.
- **Focused test:** `test_map_pass30_round9` failed first then 1 test OK; proof `captures/map-audit-pass30/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
