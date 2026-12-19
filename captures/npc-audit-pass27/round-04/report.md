# NPC audit pass 27 round 04 - TalkBox.build guards the speaker label creation, name and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created, named and attached the speaker label raw, so a failed label build could error the talk box build before the line rows.
- **Fix:** TalkBox.build wraps the speaker label creation, name and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round04.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
