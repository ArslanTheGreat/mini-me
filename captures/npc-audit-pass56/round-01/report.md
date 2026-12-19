# NPC pass 56 round 01

## Fault
Two players talking to one NPC share one model hold and overwrite each other.

## Fix
Add talkHolds keyed by model and player; acquireHold adds this player's own hold.

TEST ONLY, 0 Studio Play frames.
