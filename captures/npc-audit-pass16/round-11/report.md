# NPC audit pass 16 round 11 - TalkBox.panelOpen guards the snipe frame IsA inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen called frame:IsA raw in the SnipeHud loop, so a malformed frame errored the panel check.
- **Fix:** Call frame:IsA inside pcall and accept only a GuiObject frame.
- **Proof method:** `scripts/test/test_npc_pass16_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round11.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
