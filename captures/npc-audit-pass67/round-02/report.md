# NPC pass 67 round 02

## Fault
Refresh hides/disables prompt while page open; EdgeMenu and reveal signals refresh. could fail without the pass 67 gate.

## Fix
Refresh gates on pageOpenNow and toggles promptGui.Enabled with visibility.

TEST ONLY, 0 Studio Play frames.
