# NPC audit pass 17 round 11 - TalkBox.panelOpen guards the panel child IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen called child:IsA raw on every panel descendant, so a malformed entry errored the panel check.
- **Fix:** Call child:IsA inside pcall and accept only a GuiObject before the visible and tall checks.
- **Proof method:** `scripts/test/test_npc_pass17_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round11.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
