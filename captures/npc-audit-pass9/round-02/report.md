# NPC audit pass 9 round 02 - People.stand, sit and walkLoop refuse a non-Model

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand, People.sit and People.walkLoop read model:FindFirstChild or model:IsA before checking the argument, so a nil or non-Model argument errored.
- **Fix:** each function returns nil for a missing or non-Model argument; walkLoop checks before any model read.
- **Proof method:** `scripts/test/test_npc_pass9_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `d45f9681`
- **Test:** `scripts/test/test_npc_pass9_round02.py`
