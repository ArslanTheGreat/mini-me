# NPC pass 57 round 02

## Fault
A prompt that wants to appear while the card page is already open must wait.

## Fix
PromptShown holds a talk prompt immediately while the gate is blocked.

TEST ONLY, 0 Studio Play frames.
