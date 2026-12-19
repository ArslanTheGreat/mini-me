# NPC pass 55 round 03

## Fault
Resume must not free a walker held by a different player.

## Fix
Check HG_TalkHold and HG_TalkUserId against leavingId.

TEST ONLY, 0 Studio Play frames.
