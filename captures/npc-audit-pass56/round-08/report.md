# NPC pass 56 round 08

## Fault
PlayerRemoving resume could call MoveTo on a walker from an unloaded zone.

## Fix
resumeWalkersAfterLeave walks backwards, removes dead entries and never resumes them.

TEST ONLY, 0 Studio Play frames.
