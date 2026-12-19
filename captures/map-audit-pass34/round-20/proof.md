# Map audit pass 34 round 20 (TEST ONLY)

- **Fault:** RusticLook.paintTarget walks descendants on a non-Instance folder, so a bad instance errors the repaint target.
- **Fix:** `RusticLook.paintTarget` now returns 0, 0 unless inst is an Instance before walking its descendants.
- **Focused test:** `test_map_pass34_round20` failed first then 1 test OK; proof `captures/map-audit-pass34/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
