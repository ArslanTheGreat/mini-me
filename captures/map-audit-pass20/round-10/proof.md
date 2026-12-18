# Map audit pass 20 round 10 (TEST ONLY)

- **Fault:** `DeepWellClient.retryRefresh` applied a nil or non-table reply in BETA and retried without a bound in the map copy, so a short outage could loop forever or draw a bad state.
- **Fix:** Both copies now require `ok and type(fresh) == "table"` before `applyState(fresh)` and stop after ten tries.
- **Focused test:** test_map_pass20_round10: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
