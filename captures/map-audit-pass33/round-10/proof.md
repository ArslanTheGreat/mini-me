# Map audit pass 33 round 10 (TEST ONLY)

- **Fault:** DebugProbe.loop state joins a non-string tag into string.format, so a bad tag errors the state log line.
- **Fix:** The `DebugProbe.loop` state helper now converts a non-string tag with tostring before reading the profile.
- **Focused test:** `test_map_pass33_round10` failed first then 1 test OK; proof `captures/map-audit-pass33/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
