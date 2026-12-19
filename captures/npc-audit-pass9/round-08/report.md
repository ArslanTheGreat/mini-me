# NPC audit pass 9 round 08 - People.build sanitizes slashes in talk lines

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build stored a line containing a slash verbatim and NpcTalk uses ' / ' as its line delimiter, so one line with a slash split into two speaker lines.
- **Fix:** replace '/' with '-' in each trimmed talk line before dedupe and PersonLine join.
- **Proof method:** `scripts/test/test_npc_pass9_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `94b0642b`
- **Test:** `scripts/test/test_npc_pass9_round08.py`
