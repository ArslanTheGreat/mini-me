# NPC pass 57 round 04

## Fault
A pending prompt from an unloaded NPC must not leave a stuck entry.

## Fix
Restore loop checks Parent, IsA ProximityPrompt and IsDescendantOf workspace before enabling.

TEST ONLY, 0 Studio Play frames.
