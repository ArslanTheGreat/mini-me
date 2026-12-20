# NPC pass 62 round 18

## Fault
New model must close old talk then get its prompt and dress state.

## Fix
queueRelink defers closeLostSpeakers then NpcTalk.start; old removal close pins stay.

TEST ONLY, 0 Studio Play frames.
