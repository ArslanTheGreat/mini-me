# Map audit pass 45 round 09 (TEST ONLY)

- **Map file:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau` and byte-identical map copy `projects/hidden-gems/Server/GreatTreeRoute.luau`.
- **Function:** bridge
- **Fault:** Bridge planks 0.62 deep on 1.1 spacing left 0.48 gaps between planks and open ends, so a player could fall through the rope bridge.
- **Fix:** Add a collidable Bridge backing slab from end to end just under the plank tops so the walking surface is continuous.
- **Guard:** `part("Bridge backing", CFrame.lookAt(mid, mid + dir) * CFrame.new(0, 0.01, 0), Vector3.new(width, 0.16, span), P.plankDark, M.WoodPlanks, true)`
- **Focused test:** `test_map_pass45_round09` failed first then passed (`Ran 1 test ... OK`); fix/tests commit `85fc1188a`.
- **Pairs:** BETA and map copies are byte-identical (`cmp` OK).
- **Real Studio Play:** 0 Studio Play frames; no Studio bridge or PC is reachable from this cloud chat. Real Studio Play on TahaLaptop stays owed.

TEST ONLY. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, mine/mouth/seams/colours/payout and other lanes' files were not touched.
