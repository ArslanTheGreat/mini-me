# NPC pass 57 round 11

## Fault
Second hint must queue and show next, with no overlap or drop.

## Fix
task.delay after 3 seconds clears busy and flushes the next queued hint.

TEST ONLY, 0 Studio Play frames.
