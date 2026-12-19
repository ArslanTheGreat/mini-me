# NPC pass 56 round 10

## Fault
Removing the zone model must drop its tracked entry at once.

## Fix
Hook model.Destroying and AncestryChanged to untrack both walkers and standers.

TEST ONLY, 0 Studio Play frames.
