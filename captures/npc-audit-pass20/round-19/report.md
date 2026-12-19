# NPC audit pass 20 round 19 - NpcTalk lastLineFor guards creating and attaching HG_LastLine

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** lastLineFor created and parented HG_LastLine raw, so a malformed model could error the talk prompt.
- **Fix:** lastLineFor creates and attaches HG_LastLine inside pcall and falls back to a detached StringValue if the attach fails.
- **Proof method:** `scripts/test/test_npc_pass20_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round19.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
