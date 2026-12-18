# World audit pass 8 round 01 (TEST ONLY)

Fix commit: e8f42263

Round 01: UltimateBar held the finished outcome in the label while lastText stayed cached, so the bar stayed stuck on the outcome. Added a 3.0 s OUTCOME_HOLD cleared by draw and reset lastText in done with an immediate draw. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run an ultimate, see the outcome line on the bar for 3 s, then see FINAL n% return.
