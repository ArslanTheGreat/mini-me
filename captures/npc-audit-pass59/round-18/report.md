# NPC pass 59 round 18

## Fault
The dead player's hold must clear at once and respawn must allow talk again.

## Fix
resetPlayerTalk clears stale holds, last state and sends empty close; model proves hold drop and new acquire.

TEST ONLY, 0 Studio Play frames.
