# r08-rejoin-reset

Target 2: rejoin resets nextSwingAt on CharacterAdded and CharacterRemoving, server lastChar clears lastSwing, Carry attach resets timing; protected MineLifeClient has no HG_PickSwingReset listener (report only).

- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).
- Fix commit: 920d671e7.
