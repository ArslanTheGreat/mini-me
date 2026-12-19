# NPC pass 57 round 01

## Fault
An NPC talk prompt can show through an open card or other panel.

## Fix
TalkBox refreshes a talk prompt gate from panelOpen every Heartbeat even when the talk box is closed, and disables held talk prompts.

TEST ONLY, 0 Studio Play frames.
