# NPC pass 55 round 19

## Fault
Talk-only first hint is not saved when profile arrives late.

## Fix
Save when hasProgress or hasTalkMemory, with Save.save.

TEST ONLY, 0 Studio Play frames.
