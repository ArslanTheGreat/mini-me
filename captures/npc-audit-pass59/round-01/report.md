# NPC pass 59 round 01

## Fault
The facing budget let the first few called NPCs win every window.

## Fix
Added a FIFO turn queue, head pointer, stale limit and per-entry asked/queued fields.

TEST ONLY, 0 Studio Play frames.
