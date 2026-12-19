# NPC pass 55 round 12

## Fault
X close must clear stale hold before reading previous.

## Fix
Call releaseStaleTalks(player, nil) at the top of closed.

TEST ONLY, 0 Studio Play frames.
