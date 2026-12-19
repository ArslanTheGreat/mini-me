# Map audit pass 33 round 08 (TEST ONLY)

- **Fault:** DebugProbe.walkup accepts a non-string girl id and later joins it into a string, so a bad id errors or reads the wrong spot.
- **Fix:** `DebugProbe.walkup` now resets a non-nil, non-string girlId to sable before the default and spot lookup.
- **Focused test:** `test_map_pass33_round8` failed first then 1 test OK; proof `captures/map-audit-pass33/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
