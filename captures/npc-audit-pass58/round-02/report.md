# NPC pass 58 round 02

## Fault
The no-step branch cleared text but did not cancel pending hints.

## Fix
Both terminal branches call clearHint after the literal empty attribute line.

TEST ONLY, 0 Studio Play frames.
