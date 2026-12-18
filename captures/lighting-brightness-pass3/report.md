# Lighting brightness pass 3 of 3 (TahaLaptop, Studio Play, not saved)

Place `102583151469622` (BETA), real Studio Play frames through the local bridge
(`http://127.0.0.1:8788`, token localfix). Nothing saved, nothing published. BETA stays saved v828,
published v681.

## What changed (local code, BETA + map copies)

1. **Day/night clock hold fixed (the real cause of mixed day/night).** `ZoneLight` stored the area
   name string in `workspace.HG_DarkZone` while `DayCycle.apply` yields only on boolean `true`, so the
   server kept writing surface day values every 0.25 s over the cave fade. `ZoneLight` now sets
   `true` while any player is in a cave area and `nil` when the last one leaves.
2. **No jump to night with stars at the descent/mine mouth.** `UndergroundLight` used to write
   `Lighting.ClockTime = preset.clock` (19.0) on cave entry and re-force it every heartbeat. That put
   the sun below the horizon and showed the sky with stars in the middle of the day. The client now
   leaves the surface hour and sky alone and keeps the cave dark only through brightness, ambient,
   outdoor ambient, fog and atmosphere. Leaving a cave still restores the server's `HG_Hour`.
3. **Green dark-tier seam crystal fixed.** `VillageCavern.lightSeams` now recolours the `Core`,
   `Crack glow` and `Shard*` parts to the tier `seamColor` at runtime (the saved place crystal was
   baked green `138,206,120`). In Play: dark seam core and glow both read `168,178,172` sage.
4. **Dark shoes and pants.** `BlockyLook` pants slot is `0` again (blank stock R6 legs, plain dark
   colour, no light shoe band). Shirt stays **ROBLOX Jacket** `607785314`. BETA and map copies are
   byte-identical.
5. **Newer lighting files pushed to the place (Edit datamodel, read back equal).** 17 files:
   `UndergroundLight`, `VillageCavern`, `BlockyLook`, `GreatTreeRoute`, `DayCycle`, `AreaLight`,
   `RusticLook`, `MoodLight`, `VaultDress`, `MineLifeClient`, `WorldPaint`, `WorldMotion`,
   `ZoneLight`, `Claim`, `MineLife`, `RusticFinish`, `TownDresser`; then `ZoneLight` again with the
   dark-flag fix (plus `RushHud` and `PhysicalMining` for the walk-around fixes).

## Play states (client lighting after the fix)

| Spot | State |
| --- | --- |
| Spawn / shoes | `clock=8.93 bright=1.08 amb=58,54,53 atmoDen=0.34 haze=2.91 cave=nil` |
| Mine mouth | `clock=8.98 bright=0.28 amb=21,21,28 atmoDen=0.30 haze=1.60 dark=true cave=LightZone_Mine` |
| Dark tier (y -73) | `clock=8.98 bright=0.28 amb=21,21,28 atmoDen=0.30 haze=1.60 dark=true cave=LightZone_Mine` |
| Vault | `clock=8.98 bright=0.22 amb=26,22,36 out=22,20,32 atmoDen=0.34 haze=1.80 dark=true cave=LightZone_Vault` |
| Deep hall (4095,-77,600) | `clock=10.59 bright=0.42 amb=62,54,46 dark=true cave=LightZone_DeepHall` |
| Hollow rings (3441,46,562) | `clock=9.14 bright=1.08 amb=58,54,53 atmoDen=0.34 haze=2.90 cave=nil` (surface, cave area ends at y 46) |
| Lost Meridian portal | `clock=9.17 bright=1.08 atmoDen=0.34 haze=2.91 cave=nil` |
| NPC faces | blocky TownFolk with faces shown (Nell, Ida, Marlow visible), dark body, surface day |

The sky hour now stays day in every cave spot (`clock` equals `hour`, no night flip, no stars
override); before the fix mine mouth and dark tier read `clock=19.00` while `hour=10.3`.

## Frames (real Studio Play, `captures/lighting-brightness-pass3/`)

`p3-spawn.jpg`, `p3-shoes.jpg`, `p3-mine-mouth.jpg`, `p3-dark-tier.jpg`, `p3-vault.jpg`,
`p3-deep-hall.jpg`, `p3-hollow-rings.jpg`, `p3-lost-meridian-portal.jpg`, `p3-npc-faces.jpg`.

## Checks

- `python -m unittest scripts.test.test_light_pass3 scripts.test.test_blocky_look scripts.test.test_blocky_body`
  -> `Ran 21 tests OK (skipped=8)` (with `test_light_pass3` added: 48 tests OK with
  `test_day_cycle`, `test_lighting_writers`, `test_map_pass8_round19`).
- BETA and map copies of `BlockyLook.luau` and `GreatTreeRoute.luau` byte-identical; `UndergroundLight`,
  `VillageCavern` and `ZoneLight` carry the same edits on both sides (the map `UndergroundLight`
  keeps its pre-existing `HG_CaveSync` block).

## Still open for the owner

- Spawn/noon still shows some very bright pale stone blocks and one strong white glow at the mine
  mouth frame; the dark tier wall has one hot white glowing plaque/crystal that reads blown out.
- Other `main` lighting/script files remain ahead of the saved place (we pushed the lighting set
  named above; nothing was saved).
