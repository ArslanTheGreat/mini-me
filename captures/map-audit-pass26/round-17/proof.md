# Map audit pass 26 round 17 (TEST ONLY)

- **Fault:** HG_ReturnToTown.waitFor calls FindFirstChild on a non-Instance parent after a failed WaitForChild pcall, so a bad parent errors the return pad boot.
- **Fix:** `waitFor` now returns nil unless parent is an Instance before it waits or looks up a child.
- **Focused test:** `test_map_pass26_round17` failed first then 1 test OK; proof `captures/map-audit-pass26/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
