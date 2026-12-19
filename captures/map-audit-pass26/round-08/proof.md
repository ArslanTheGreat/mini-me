# Map audit pass 26 round 08 (TEST ONLY)

- **Fault:** MineAir heartbeat loop reads Position on a non-BasePart root or hum host, so a bad character or host errors the loop.
- **Fix:** The loop now reads the player eye only from a BasePart root and removes hums whose host is not a BasePart.
- **Focused test:** `test_map_pass26_round8` failed first then 1 test OK; proof `captures/map-audit-pass26/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
