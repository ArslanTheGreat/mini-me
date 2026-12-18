# Map audit pass 33 round 17 (TEST ONLY)

- **Fault:** TreeDepth.start OnInvoke compares a non-string action, so a bad action reads as unknown instead of being rejected cleanly.
- **Fix:** `TreeDepth.start` OnInvoke now returns nil unless action is a string before the Rebuild or Count check.
- **Focused test:** `test_map_pass33_round17` failed first then 1 test OK; proof `captures/map-audit-pass33/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
