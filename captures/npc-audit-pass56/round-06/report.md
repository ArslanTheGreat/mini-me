# NPC pass 56 round 06

## Fault
Unloaded zone can leave a tracked walker orphan.

## Fix
walkerAlive checks workspace descent; bindModelCleanup hooks Destroying and AncestryChanged.

TEST ONLY, 0 Studio Play frames.
