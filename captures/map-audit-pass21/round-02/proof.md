# Map audit pass 21 round 02 (TEST ONLY)

- **Fault:** Deep Well gate: `HG_DeepGate.send` uses `HumanoidRootPart` as a BasePart without checking its class, so a bad character root errors the gate trigger instead of refusing the move.
- **Fix:** `HG_DeepGate.send` now requires `root and root:IsA("BasePart") and humanoid and humanoid.Health > 0` before the pre-stream and move.
- **Focused test:** `test_map_pass21_round2` 1 test OK; proof `captures/map-audit-pass21/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
