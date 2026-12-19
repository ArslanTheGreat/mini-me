# NPC pass 52 round 06

## Fault
On a fresh empty server the control probe indexed GetPlayers()[1] and used a nil player for Pull, Seed and State.

## Fix
OnInvoke resolves a real player, refuses Pull with no player and returns 0 for Seed and State when empty.

TEST ONLY, 0 Studio Play frames.
