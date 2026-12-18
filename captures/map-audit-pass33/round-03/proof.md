# Map audit pass 33 round 03 (TEST ONLY)

- **Fault:** DebugProbe.liveRoot reads Character on a non-Instance player, so a bad player errors the live root search.
- **Fix:** `DebugProbe.liveRoot` now returns nil, nil unless player is an Instance before the character wait loop.
- **Focused test:** `test_map_pass33_round3` failed first then 1 test OK; proof `captures/map-audit-pass33/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
