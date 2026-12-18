# NPC audit pass 11 round 08 - TownFolk path sampling rejects huge and non-finite lengths

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathSamples and pathClear computed math.ceil(length / step) with no finite check or cap, so huge finite waypoint coordinates could trigger an enormous sample loop and raycast flood.
- **Fix:** add MAX_PATH_SAMPLES 512, reject non-finite length and NaN, infinite or oversized sample counts, and clamp to at least one sample.
- **Proof method:** `scripts/test/test_npc_pass11_round08.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a73c776`
- **Test:** `scripts/test/test_npc_pass11_round08.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
