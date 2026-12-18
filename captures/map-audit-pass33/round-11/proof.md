# Map audit pass 33 round 11 (TEST ONLY)

- **Fault:** DebugProbe.loop2 bondOf indexes bond with a non-string id, so a bad id can read the wrong bond or error.
- **Fix:** The `DebugProbe.loop2` bondOf helper now returns ? unless id is a string before checking the cards module.
- **Focused test:** `test_map_pass33_round11` failed first then 1 test OK; proof `captures/map-audit-pass33/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
