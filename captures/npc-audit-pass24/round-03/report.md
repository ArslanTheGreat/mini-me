# NPC audit pass 24 round 03 - TalkBox guards box.Visible reads in watch, Escape and CharacterRemoving inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox watch, the Escape handler and CharacterRemoving read box.Visible raw, so a failed visibility read could error the heartbeat or the respawn cleanup.
- **Fix:** TalkBox.watch, the Escape handler and CharacterRemoving wrap their box.Visible reads inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round03.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
