# Map audit pass 21 round 06 (TEST ONLY)

- **Fault:** Grade III seam reach: `OreRevamp.near` reads `root.Position` without checking the root is a BasePart, so a bad `HumanoidRootPart` errors the hit check.
- **Fix:** `OreRevamp.near` now requires `root:IsA("BasePart")` before reading its position.
- **Focused test:** `test_map_pass21_round6` 1 test OK; proof `captures/map-audit-pass21/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
