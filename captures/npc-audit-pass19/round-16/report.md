# NPC audit pass 19 round 16 - TalkBox.panelOpen guards the snipe frame lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen called snipe:FindFirstChild raw, so a malformed SnipeHud errored the panel check every frame.
- **Fix:** Wrap snipe:FindFirstChild(name, true) inside pcall and skip the frame on a failed lookup.
- **Proof method:** `scripts/test/test_npc_pass19_round16.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round16.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
