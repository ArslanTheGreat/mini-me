# Map audit pass 21 round 16 (TEST ONLY)

- **Fault:** Quest tracker: `Guidance.seamSpot` casts `HumanoidRootPart`/`PrimaryPart` to `BasePart` before reading `.Position`, so a bad root errors quest target picking.
- **Fix:** The `Guidance.seamSpot` lookup in both copies now clears `root` to nil unless `root:IsA("BasePart")`, while the tick keeps the origin `rootY` finite BasePart guard.
- **Focused test:** `test_map_pass21_round16` 1 test OK; proof `captures/map-audit-pass21/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
