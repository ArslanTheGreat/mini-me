# NPC pass 55 round 15

## Fault
BETA/map NpcTalk copies must match with two all-hold calls.

## Fix
Keep both copies identical and two releaseStaleTalks(player, nil) calls.

TEST ONLY, 0 Studio Play frames.
