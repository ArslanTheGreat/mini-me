# NPC pass 52 round 05

## Fault
An existing non-Folder TownFolk object was destroyed, and a failed folder create left a nil holder used later.

## Fix
start checks holder IsA Folder and stops quietly on wrong class or nil folder.

TEST ONLY, 0 Studio Play frames.
