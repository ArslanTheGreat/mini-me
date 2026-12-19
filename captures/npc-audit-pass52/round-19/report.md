# NPC pass 52 round 19

## Fault
setPrompts removed dead prompts from the prompts list but left them in wired, growing the table on rebuilds.

## Fix
setPrompts clears wired[prompt] when it removes a dead prompt.

TEST ONLY, 0 Studio Play frames.
