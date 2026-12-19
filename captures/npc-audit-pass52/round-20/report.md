# NPC pass 52 round 20

## Fault
talkDone and accept called record with any player value, so nil or non-Instance input could error before returning.

## Fix
Both functions return false at the top for a non-Instance player.

TEST ONLY, 0 Studio Play frames.
