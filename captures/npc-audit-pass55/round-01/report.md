# NPC pass 55 round 01

## Fault
A player leaving can leave a walker paused instead of resuming its loop.

## Fix
Add resumeWalkersAfterLeave and connect it to PlayerRemoving.

TEST ONLY, 0 Studio Play frames.
