# Map audit pass 27 round 01 (TEST ONLY)

- **Fault:** SeamFloor.start accepts a non-Instance or non-BasePart seam and reads Position and parent on it, so a bad seam shard errors the seam floor build.
- **Fix:** `SeamFloor.start` now requires `typeof(seam) == "Instance"` and `seam:IsA("BasePart")` before Position, params or FloorY.
- **Focused test:** `test_map_pass27_round1` failed first then 1 test OK; proof `captures/map-audit-pass27/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
