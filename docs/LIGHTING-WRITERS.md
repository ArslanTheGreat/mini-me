# Lighting writers

Read-only survey, 12 Dec 2026, from `projects/hidden-gems-beta/src` and
`projects/hidden-gems-beta/extracted`. No fix in this job.

The owner's report: the world shows mixed day and night patches, caves should be dark at
all times, and every player should see the same light.

Part lights are not counted here. Many files set `PointLight.Brightness` or
`SpotLight.Brightness` on a built prop (`VaultFix:74`, `VaultSurfaces:96`, `WorldMotion`,
`AreaLight`'s rig and so on). Those are local lamps, not the world light. This list is every
write to the **global** `Lighting` service and to its `Atmosphere`.

## 1. The writer list

`S` = server, writes the shared Lighting, so every player sees it.
`C` = client, writes only that player's own Lighting.

| # | File:line | S/C | When it runs | What it writes |
|---|-----------|-----|--------------|----------------|
| 1 | `src/server/DayCycle.luau:118-142` | S | `start()` at boot, then `Heartbeat` every 0.25 s, forever | `ClockTime` = hour of the cycle (starts 08.0, 45 real minutes a day), `Brightness` 0.95..2.60, `Ambient`, `OutdoorAmbient`, `ColorShift_Top`, `ColorShift_Bottom`, `ExposureCompensation` 0.22..0.32, `FogColor`, `FogEnd` = 1200, `EnvironmentDiffuseScale` 0.35, `EnvironmentSpecularScale` 0.30, `GlobalShadows` true, `ShadowSoftness` 0.3, `GeographicLatitude` 24, and `Atmosphere` Colour, Decay, `Density` 0.20..0.34, `Haze` 1.0..3.4 |
| 2 | `src/server/AreaLight.luau:103-113` | S | `Light.start()`, called twice at boot: `VillageCavern:1014`, and again at `:1055` after the look pass | Only when `workspace.HG_DayCycle` is not true: `ClockTime` 19.0, `Brightness` 0.22, `Ambient` (16,16,22), `OutdoorAmbient` (14,16,24), `FogEnd` 1200, `FogColor` (52,54,62). Then always: `Atmosphere.Density` 0.08, `Atmosphere.Haze` 0.5 |
| 3 | `src/server/VaultDress.luau:176-181` | S | `VaultDress.start()` once at boot, from `VillageCavern:984` | `Ambient` and `OutdoorAmbient` (20,19,22), `Brightness` 1.1, `FogStart` 12, `FogEnd` **90**, `FogColor` (14,14,18). Global: the whole server gets 90-stud vault fog at this moment |
| 4 | `src/server/VillageCavern.luau:143-153` | S | `applyPalette()`, first line of `Cavern.start()` at boot (`:642`) | `ClockTime` 17.3, `Brightness` 1.5, `ExposureCompensation` 0, `Ambient` (44,36,36), `OutdoorAmbient` (84,70,66), `ColorShift_Top` (255,206,158), `ColorShift_Bottom` (58,64,82), `EnvironmentDiffuseScale` 0.45, `EnvironmentSpecularScale` 0.35, `GlobalShadows` true, `ShadowSoftness` 0.3 |
| 5 | `src/server/RusticLook.luau:331-345` | S | `Look.dusk()`, from `Look.start()` at boot (`:902`) | **Fallback only.** When `DayCycle` loads it starts the cycle and returns without a write. If the module is missing: `ClockTime` 18.1, `Brightness` 1.5, `Ambient` (74,60,62), `OutdoorAmbient` (138,104,88), `ColorShift_Top` (255,188,142), `ColorShift_Bottom` (86,64,58), `ExposureCompensation` 0.32, `EnvironmentDiffuseScale` 0.35, `Atmosphere.Density` >= 0.30, `Atmosphere.Haze` >= 3.0 |
| 6 | `src/client/UndergroundLight.luau:93-99` | C | Every frame while the player is in a dark volume, plus a zone check every 0.2 s, from `Heartbeat` at the bottom of the file | The dark preset: `ClockTime` 19.0, `Brightness` 0.22, `Ambient` (16,16,22), `OutdoorAmbient` (14,16,24), `FogColor` (52,54,62), `ExposureCompensation` 0 |
| 7 | `src/client/UndergroundLight.luau:107-119` | C | Every 0.2 s while the player is on the surface | The server's published sky: `ClockTime`, `Brightness`, `Ambient`, `OutdoorAmbient`, `FogColor`, `ExposureCompensation`, read from `workspace.HG_Sky` |
| 8 | `src/client/MineLifeClient.luau:305-308` | C | On each crossing of **y = -20**, from a 0.3 s poll: eight ramp steps 0.05 s apart | Below: `Atmosphere.Haze` 0.95, `Atmosphere.Density` 0.34, `Brightness` 0.85, `Ambient` (64,50,46). Above: 0.45 / 0.18 / 1.5 / (44,36,36) |
| 9 | `src/client/QualityClient.luau:26-27` | C | On the quality toggle (G key or the QUALITY row), not at boot | `GlobalShadows` on/off, `ShadowSoftness` 0.2 / 0 |

**Count: 9 write sites in 8 files — 5 server files, 3 client files.**

`extracted/` has no writer. Its only `ClockTime` mentions are recorded values in
`REPORT-world.md:17` and `REPORT-village.md:150`, from when the place was read.

## 2. Three questions, one line each

- **Is there more than one writer?** Yes: five server files at boot (`VillageCavern`,
  `VaultDress`, `AreaLight` twice, `RusticLook`, `DayCycle`) and three client files at play
  (`UndergroundLight`, `MineLifeClient`, `QualityClient`).
- **Does anything write lighting from a `LocalScript` or per player?** Yes, three:
  `UndergroundLight` (dark preset inside a volume, sky restore outside), `MineLifeClient`
  (its own mine mood below y -20), `QualityClient` (shadows). These are the mixed patches:
  they disagree with each other and with the server.
- **Does the mine get its own lighting, or does it inherit the surface cycle?** It inherits it
  from the server and then gets a copy over the top on each client: there is no server-side
  mine preset any more, only one shared `DARK` table in `UndergroundLight`, so every tier
  gets the same numbers.

### Why the screen shows both at once

`DayCycle` writes the surface every 0.25 s on the server. `UndergroundLight` compares the
live values with its dark target and rewrites them within 0.2 s, and every frame while the
player is inside. So inside the workings the two writers alternate about five times a
second: dusk from the server, near-black from the client. `MineLifeClient` adds a third
target (brightness 0.85 below y -20) and `UndergroundLight` adds 0.22, so they overwrite
each other in turn. That is the mixed day and night.

Two more disagreements, same cause:

- `MineLifeClient` uses a **height** (`y < -20`); `UndergroundLight` uses a **volume**
  measured from `VillageCavern` or `BETA_Nodes`. Near the mouth and the stairs they
  disagree, so one applies the dark preset where the other applies the sky.
- `VaultDress` writes a **global** fog of 12..90 at boot for one room. Every player sees the
  vault fog until `DayCycle` next writes `FogEnd` 1200.

`RESUME.md:976` says `UndergroundLight` "no longer writes Lighting (that was the fight)".
The file on disk **does** write it, at lines 93-99 and 107-119. The doc is out of date.

## 3. The zone map

Zone names come from the owner. Where the code has no separate name for a zone, the
nearest real structure is given. `Zones.luau` knows two dark volumes only: `mine`
(-30 to -6) and `cavern` (-400 to -30), and `Zones.isDark` is true for both.

| Zone | Where it is in the code | Own fixed clock or brightness? | Verdict |
|------|-------------------------|-------------------------------|---------|
| Mine volume (mouth, shaft, stairs) | `Zones.volumes.mine`, y -30..-6 | none; `UndergroundLight` copies one shared `DARK` (clock 19.0, brightness 0.22) | **inherits** |
| Tier 1, Timber workings | `Cavern.TIERS` id `timber`, floor -34 | none | **inherits** |
| Tier 2, Dark basalt | `Cavern.TIERS` id `dark`, floor -76 | none | **inherits** |
| Tier 3, the vault | `Cavern.TIERS` id `vault`, floor -118; mood written by `VaultDress` | a global one-shot at boot (fog 12..90, brightness 1.1); not per player, and `DayCycle` overwrites it | **inherits** at play time |
| Deep well shaft and stairs | `DeepWell` model, inside the cavern volume | none; `DeepWell.luau` has no `Lighting` write at all | **inherits** |
| Deep hall | lower cavern rooms, no separate ID in the code | none | **inherits** |
| Deep trail | lower cavern rooms, no separate ID in the code | none | **inherits** |

**7 dark zones, 0 with their own fixed clock or brightness, 7 inherit.**

The dark side is one preset for the whole underground. Nothing in the code reads which tier
the player is on, so the vault, the dark basalt tier and the timber workings get the same
19.0 / 0.22. The owner wants "caves dark at all times"; today the caves are dark only while
`UndergroundLight` wins the write, and bright again whenever it loses.

## 4. What a fix would have to settle (not done here)

1. One owner for the surface light: `DayCycle` on the server.
2. One owner for the underground light, per player, on the client, with the server's cycle
   not fighting it: either the cycle stops for a player inside, or the client stops copying
   the sky while inside.
3. One zone test. `Zones.of` is the only one that agrees with the built world; `y < -20` is
   not.
4. Per-tier presets, if the owner wants the vault darker than the timber tier.
5. Remove the boot-time global writes that `DayCycle` then overwrites (`VaultDress` fog,
   `AreaLight` baseline), or make them zone-scoped so they cannot leak.
6. Correct `RESUME.md:976`.
