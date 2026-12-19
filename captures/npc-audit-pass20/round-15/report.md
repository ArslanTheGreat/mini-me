# NPC audit pass 20 round 15 - People turns health display off as well as name display

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People hid name and health distance but never set HealthDisplayType, leaving the humanoid health display on its default.
- **Fix:** People.build sets humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff.
- **Proof method:** `scripts/test/test_npc_pass20_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round15.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
