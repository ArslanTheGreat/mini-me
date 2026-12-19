# NPC pass 54 round 04

## Fault
Stale hold state must clear the hold, the user id and the old said line.

## Fix
Clear HG_TalkHold, HG_TalkUserId and said.Value in releaseStaleTalks.

TEST ONLY, 0 Studio Play frames.
