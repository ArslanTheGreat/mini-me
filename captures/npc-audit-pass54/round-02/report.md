# NPC pass 54 round 02

## Fault
Click talk switches last[player] but leaves a stale hold on the previous TownFolk model.

## Fix
Call releaseStaleTalks(player, model) in clickSpeak before writing last[player].

TEST ONLY, 0 Studio Play frames.
