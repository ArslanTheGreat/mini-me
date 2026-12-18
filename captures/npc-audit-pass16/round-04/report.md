# NPC audit pass 16 round 04 - People heartbeat reads model:GetPivot inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The People heartbeat called model:GetPivot raw, so a malformed model errored the anchor fallback.
- **Fix:** Read model:GetPivot inside pcall and use only a finite pivot Position.
- **Proof method:** `scripts/test/test_npc_pass16_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round04.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
