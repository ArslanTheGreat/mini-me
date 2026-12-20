# NPC pass 58 round 03

## Fault
A third hint arriving while the first gap is running must wait, not vanish.

## Fix
queueHint explicitly inserts into the queue and returns while busy.

TEST ONLY, 0 Studio Play frames.
