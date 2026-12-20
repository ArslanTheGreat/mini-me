# NPC pass 59 round 05

## Fault
With 4 rays per window, 20 NPCs need at least 5 windows; none may starve.

## Fix
FIFO simulation proves every NPC gets a turn in windows 1-5 and no NPC is starved forever.

TEST ONLY, 0 Studio Play frames.
