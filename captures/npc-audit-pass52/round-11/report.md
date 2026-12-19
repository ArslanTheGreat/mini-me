# NPC pass 52 round 11

## Fault
Pull OnServerInvoke accepted any player value and any count type before state work.

## Fix
OnServerInvoke rejects a non-Instance player and any count other than nil, 1 or 10 before pull work.

TEST ONLY, 0 Studio Play frames.
