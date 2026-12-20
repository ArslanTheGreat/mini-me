# NPC pass 58 round 12

## Fault
A non-talk E prompt firing must hold the talk prompt on the same press.

## Fix
TalkBox connects PromptTriggered, records os.clock when sharesTalkKey fires and refreshes the gate.

TEST ONLY, 0 Studio Play frames.
