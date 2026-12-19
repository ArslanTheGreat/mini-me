# Map audit pass 31 round 18 (TEST ONLY)

- **Fault:** HG_DeepGate.yawOf calls GetAttribute on a non-Instance gate, so a bad gate errors the arrival yaw lookup.
- **Fix:** `HG_DeepGate.yawOf` now returns 0 unless gate is an Instance before reading the ArriveYaw attribute.
- **Focused test:** `test_map_pass31_round18` failed first then 1 test OK; proof `captures/map-audit-pass31/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
