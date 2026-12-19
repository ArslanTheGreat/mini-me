# NPC pass 54 round 06

## Fault
The NpcTalk copies must stay byte-identical with two call sites.

## Fix
Keep both NpcTalk copies identical and call releaseStaleTalks in both click and prompt paths.

TEST ONLY, 0 Studio Play frames.
