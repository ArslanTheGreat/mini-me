# NPC pass 58 round 11

## Fault
A restored prompt must show once and not be re-enabled in a loop.

## Fix
heldTalkPrompts is cleared before the single restore loop; only one Enabled=true assignment exists inside it.

TEST ONLY, 0 Studio Play frames.
