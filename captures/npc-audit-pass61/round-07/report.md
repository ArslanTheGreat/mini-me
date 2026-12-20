# NPC pass 61 round 07

## Fault
Ride signals must stay identical while talk opens and closes.

## Fix
Talk open and close snapshot before old stopWalk/giveWalkBack calls and restore after.

TEST ONLY, 0 Studio Play frames.
