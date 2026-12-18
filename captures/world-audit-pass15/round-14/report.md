# World audit pass 15 round 14 (TEST ONLY)

Fix commit: ca44a866

Round 14: TravelDoorsClient.selectPrompt prompt type. SelectPrompt stored any value as selectedPrompt and refreshPrompt read Parent and Enabled straight away, so a malformed prompt errored the prompt selection. SelectPrompt now clears a non-nil non-Instance prompt to nil before refreshPrompt. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
