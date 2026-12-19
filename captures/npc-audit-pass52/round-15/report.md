# NPC pass 52 round 15

## Fault
clickSpeak wrote player.UserId and state when an event delivered no player.

## Fix
clickSpeak returns at the top when player is nil before any state write.

TEST ONLY, 0 Studio Play frames.
