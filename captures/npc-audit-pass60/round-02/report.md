# NPC pass 60 round 02

## Fault
A model removed from tracked could keep a queued facing turn.

## Fix
untrack calls dropFacingTurn before removing the model.

TEST ONLY, 0 Studio Play frames.
