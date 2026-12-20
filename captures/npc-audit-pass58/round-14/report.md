# NPC pass 58 round 14

## Fault
The held prompt must come back on the next press without being lost.

## Fix
watch refreshes every Heartbeat; cooldown expires and refreshTalkPrompts restores the prompt.

TEST ONLY, 0 Studio Play frames.
