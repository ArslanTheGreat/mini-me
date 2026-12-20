# NPC pass 58 round 09

## Fault
Restore must check range before enabling the prompt again.

## Fix
Restore loop requires promptInRange(prompt) before the existing Enabled=false -> true step.

TEST ONLY, 0 Studio Play frames.
