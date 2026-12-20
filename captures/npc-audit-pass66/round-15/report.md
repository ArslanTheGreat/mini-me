# NPC pass 66 round 15

## Fault
TalkBox had no 30-second expiry for held prompts away from an NPC.

## Fix
Source pins for TALK_PROMPT_AWAY_SECONDS, mark/clear/expire helpers and clear of held records.

TEST ONLY, 0 Studio Play frames.
