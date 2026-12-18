# Map audit pass 33 round 15 (TEST ONLY)

- **Fault:** Nodes.build calls FindFirstChild on a non-Instance root, so a bad root errors node adoption.
- **Fix:** `Nodes.build` now returns an empty list and 0 when root is non-nil and not an Instance before reading parent.
- **Focused test:** `test_map_pass33_round15` failed first then 1 test OK; proof `captures/map-audit-pass33/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
