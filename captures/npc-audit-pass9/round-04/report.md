# NPC audit pass 9 round 04 - heartbeat ignores a malformed player root

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The People heartbeat read hrp.Position from any HumanoidRootPart and did arithmetic on it, so a malformed or nil Position crashed the whole NPC loop.
- **Fix:** read pos = hrp and hrp.Position, require finite X/Y/Z and a finite distance before using it as the nearest player.
- **Proof method:** `scripts/test/test_npc_pass9_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `d45f9681`
- **Test:** `scripts/test/test_npc_pass9_round04.py`
