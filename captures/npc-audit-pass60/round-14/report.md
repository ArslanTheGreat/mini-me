# NPC pass 60 round 14

## Fault
Empty or placeholder talk lines could reach a prompt or speech path.

## Fix
Sanitizer filters empty and placeholder values, dedupes and falls back to DEFAULT or Morning.

TEST ONLY, 0 Studio Play frames.
