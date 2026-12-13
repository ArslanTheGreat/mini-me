# BETA crown removal, pass 154, not yet run

The Studio bridge went down with `HTTP 530 ... error code: 1033` (Cloudflare tunnel not found)
before this could run. Nothing was deleted, nothing was saved, so BETA stays at v402.

## What is in the plan
`beta-crown-removal-plan.luau` holds 135 parts that pass 154 lowered to the ground and that
must now come out of the place: 112 `GiantCrown`, 22 `Layered canopy`, 1 `Layered green crown`.
Each row was matched by name + X/Z against the pre-seat scan, so the Y in the row is its real
original height. The script puts each part back at that height and then destroys it.

Run it with the studio that is currently connected:

    ROBLOX_MCP_STUDIO_ID=<id> python3 tools/beta_bridge.py luau --dm Edit \
      --code-file captures/p154/beta-crown-removal-plan.luau --timeout 220

## What stays
- The 11 models lowered in v402 (5 `Lantern string`, 4 `Wall vine`, `Hanging vine`,
  `Gate flower box`).
- 289 lowered `RimLeaf` / `Overhanging frond` / `VineLeaf` that landed on rim rock, stratum
  and bedrock: they read as bushes, not as plates. None landed on paving or a roof.
- 2 `Gate ivy` (x 3958.2 z 744.6 and x 4041.0 z 744.6), still floating, left on purpose.

## Then
Save with `take before` / `save` / `take after` / `diff` / `gate`, and capture the spawn view
(3985, 12, 845 -> 4200, 6, 760) again in Play.
