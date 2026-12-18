# Map audit pass 33 round 09 (TEST ONLY)

- **Fault:** DebugProbe.death watch reads FindFirstChildOfClass on a non-Instance character, so a bad character errors the death listener.
- **Fix:** The `DebugProbe.death` watch helper now returns unless character is an Instance before reading its Humanoid.
- **Focused test:** `test_map_pass33_round9` failed first then 1 test OK; proof `captures/map-audit-pass33/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
