# NPC pass 60 round 16

## Fault
The prompt trigger route used raw linesFor or DEFAULT without placeholder filtering.

## Fix
Prompt-trigger route calls sanitizeTalkLines after the empty default fallback.

TEST ONLY, 0 Studio Play frames.
