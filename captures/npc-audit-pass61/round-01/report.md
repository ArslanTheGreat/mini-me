# NPC pass 61 round 01

## Fault
The prompt edge had hysteresis only for held restore, not for live movement.

## Fix
Added edge base, distance, clear and update helpers with show and clear counters.

TEST ONLY, 0 Studio Play frames.
