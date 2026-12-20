# NPC pass 65 round 15

## Fault
Multiple queued hints must not stack or show together.

## Fix
Model drains queued hints one per timer; timer hides, clears rect and calls showNextHint.

TEST ONLY, 0 Studio Play frames.
