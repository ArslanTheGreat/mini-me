# Map audit pass 30 round 18 (TEST ONLY)

- **Fault:** ItemVisuals.attachBoard calls FindFirstChild on a non-Instance character, so a bad character errors the board attach.
- **Fix:** `ItemVisuals.attachBoard` now returns nil unless character is an Instance before finding HumanoidRootPart.
- **Focused test:** `test_map_pass30_round18` failed first then 1 test OK; proof `captures/map-audit-pass30/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
