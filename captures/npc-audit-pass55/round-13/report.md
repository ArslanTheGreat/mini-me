# NPC pass 55 round 13

## Fault
Leave and respawn must clear every stale hold for the player.

## Fix
Call releaseStaleTalks(player, nil) before last[player] = nil in resetPlayerTalk.

TEST ONLY, 0 Studio Play frames.
