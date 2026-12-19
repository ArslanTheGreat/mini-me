# NPC pass 54 round 03

## Fault
Prompt Triggered switches last[player] but leaves a stale hold on the previous TownFolk model.

## Fix
Call releaseStaleTalks(player, model) in prompt Triggered before writing last[player].

TEST ONLY, 0 Studio Play frames.
