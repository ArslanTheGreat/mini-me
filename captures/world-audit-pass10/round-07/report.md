# World audit pass 10 round 07 (TEST ONLY)

Fix commit: dc04ba2b

Round 07: UltimateCinema Cinema.play guards a non-table opts. Normalized `opts` to `{}` when `type(opts) ~= "table"` before reading `opts.seconds`, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
