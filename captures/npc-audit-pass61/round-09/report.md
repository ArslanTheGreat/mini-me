# NPC pass 61 round 09

## Fault
TalkBox must not directly write any ride cancel or speed field.

## Fix
No direct ride attribute writes in TalkBox; ride restore uses snapshot only.

TEST ONLY, 0 Studio Play frames.
