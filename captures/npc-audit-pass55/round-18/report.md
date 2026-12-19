# NPC pass 55 round 18

## Fault
Late profile restore drops first-step npcDoneKey when saved is empty.

## Fix
Copy pending.npcDoneKey when saved key is empty for the same step.

TEST ONLY, 0 Studio Play frames.
