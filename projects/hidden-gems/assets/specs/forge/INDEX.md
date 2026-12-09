# v59 Whole-World Asset Forge

Generated from `assets/forge/catalog.json`. Every named visual asset has a
three-view triplet, the seven-point numerical contract, a runtime owner and a
mesh block. The Hero view is absolute ground truth.

**116 assets** across **10 families**.

| Family | Count | Sheets |
| --- | ---: | --- |
| `gem` | 21 | [`gem/`](gem/) |
| `card` | 12 | [`card/`](card/) |
| `muse` | 12 | [`muse/`](muse/) |
| `creature` | 9 | [`creature/`](creature/) |
| `boss` | 1 | [`boss/`](boss/) |
| `character` | 14 | [`character/`](character/) |
| `machine` | 7 | [`machine/`](machine/) |
| `tool` | 11 | [`tool/`](tool/) |
| `place` | 21 | [`place/`](place/) |
| `structure` | 8 | [`structure/`](structure/) |

## Coverage

- gems: **21**
- creatures: **10**
- characters: **14**
- machines: **7**
- tools: **11**
- places: **21**
- structures: **8**
- cards: **12**
- muses: **12**

## Process

1. Author the Hero view before geometry.
2. Check the orthographic Turnaround inside the bounding box.
3. Explode the parts without moving the pivot or interaction socket.
4. Fill all seven numeric points, including conflict resolution.
5. Build primitives from the same sheet; a future mesh must hit the same landmarks.
6. Verify visuals, collision, LOD and runtime owner with a headless contract.

## Individual sheets

### Gem

- [Abyssal Opal](gem/gem_abyssal_opal.md) — `gem_abyssal_opal`
- [Amara](gem/gem_amara.md) — `gem_amara`
- [Aster](gem/gem_aster.md) — `gem_aster`
- [Auric](gem/gem_auric.md) — `gem_auric`
- [Cinder](gem/gem_cinder.md) — `gem_cinder`
- [Halcyon](gem/gem_halcyon.md) — `gem_halcyon`
- [Ignis Ruby](gem/gem_ignis_ruby.md) — `gem_ignis_ruby`
- [Juno](gem/gem_juno.md) — `gem_juno`
- [Kelp Amber](gem/gem_kelp_amber.md) — `gem_kelp_amber`
- [Lumen](gem/gem_lumen.md) — `gem_lumen`
- [Magma Heart Diamond](gem/gem_magma_heart_diamond.md) — `gem_magma_heart_diamond`
- [Mica](gem/gem_mica.md) — `gem_mica`
- [Obsidian Shard](gem/gem_obsidian_shard.md) — `gem_obsidian_shard`
- [Petra](gem/gem_petra.md) — `gem_petra`
- [Sunlit Reef Pearl](gem/gem_reef_pearl.md) — `gem_reef_pearl`
- [Ruin Garnet](gem/gem_ruin_garnet.md) — `gem_ruin_garnet`
- [Sable](gem/gem_sable.md) — `gem_sable`
- [Selene](gem/gem_selene.md) — `gem_selene`
- [Trench Sapphire](gem/gem_trench_sapphire.md) — `gem_trench_sapphire`
- [Twilight Aquamarine](gem/gem_twilight_aquamarine.md) — `gem_twilight_aquamarine`
- [Vesper](gem/gem_vesper.md) — `gem_vesper`

### Card

- [Amara Inspect Card](card/card_amara.md) — `card_amara`
- [Aster Inspect Card](card/card_aster.md) — `card_aster`
- [Auric Inspect Card](card/card_auric.md) — `card_auric`
- [Cinder Inspect Card](card/card_cinder.md) — `card_cinder`
- [Halcyon Inspect Card](card/card_halcyon.md) — `card_halcyon`
- [Juno Inspect Card](card/card_juno.md) — `card_juno`
- [Lumen Inspect Card](card/card_lumen.md) — `card_lumen`
- [Mica Inspect Card](card/card_mica.md) — `card_mica`
- [Petra Inspect Card](card/card_petra.md) — `card_petra`
- [Sable Inspect Card](card/card_sable.md) — `card_sable`
- [Selene Inspect Card](card/card_selene.md) — `card_selene`
- [Vesper Inspect Card](card/card_vesper.md) — `card_vesper`

### Muse

- [Amara Muse Spirit](muse/muse_amara.md) — `muse_amara`
- [Aster Muse Spirit](muse/muse_aster.md) — `muse_aster`
- [Auric Muse Spirit](muse/muse_auric.md) — `muse_auric`
- [Cinder Muse Spirit](muse/muse_cinder.md) — `muse_cinder`
- [Halcyon Muse Spirit](muse/muse_halcyon.md) — `muse_halcyon`
- [Juno Muse Spirit](muse/muse_juno.md) — `muse_juno`
- [Lumen Muse Spirit](muse/muse_lumen.md) — `muse_lumen`
- [Mica Muse Spirit](muse/muse_mica.md) — `muse_mica`
- [Petra Muse Spirit](muse/muse_petra.md) — `muse_petra`
- [Sable Muse Spirit](muse/muse_sable.md) — `muse_sable`
- [Selene Muse Spirit](muse/muse_selene.md) — `muse_selene`
- [Vesper Muse Spirit](muse/muse_vesper.md) — `muse_vesper`

### Creature

- [Emberling](creature/creature_emberling.md) — `creature_emberling`
- [Lake Glimmerfish](creature/creature_lake_glimmer.md) — `creature_lake_glimmer`
- [Meadow Hopper](creature/creature_meadow_hopper.md) — `creature_meadow_hopper`
- [Pine Stag](creature/creature_pine_stag.md) — `creature_pine_stag`
- [Reef Ray](creature/creature_reef_ray.md) — `creature_reef_ray`
- [Sky Ray](creature/creature_sky_ray.md) — `creature_sky_ray`
- [The Aetherwing](creature/mythical_aetherwing.md) — `mythical_aetherwing`
- [Aurora, the Frost Stag](creature/mythical_aurora.md) — `mythical_aurora`
- [The Tidecrown](creature/mythical_tidecrown.md) — `mythical_tidecrown`

### Boss

- [Abyssal Warden](boss/boss_abyssal_warden.md) — `boss_abyssal_warden`

### Character

- [Cato the Ash Guide](character/abyss_npc_cato.md) — `abyss_npc_cato`
- [Ignis the Forgekeeper](character/abyss_npc_ignis.md) — `abyss_npc_ignis`
- [Ione the Kelpwarden](character/abyss_npc_ione.md) — `abyss_npc_ione`
- [Marlow the Sounder](character/abyss_npc_marlow.md) — `abyss_npc_marlow`
- [Nix the Trench Scout](character/abyss_npc_nix.md) — `abyss_npc_nix`
- [Orra the Archivist](character/abyss_npc_orra.md) — `abyss_npc_orra`
- [Tethys the Domekeeper](character/abyss_npc_tethys.md) — `abyss_npc_tethys`
- [Vale the Bell Diver](character/abyss_npc_vale.md) — `abyss_npc_vale`
- [Bram](character/character_bram_foreman.md) — `character_bram_foreman`
- [Mica](character/character_mica_miner.md) — `character_mica_miner`
- [Nell](character/character_nell_prospector.md) — `character_nell_prospector`
- [Nia](character/wayfarer_nia.md) — `wayfarer_nia`
- [Orin](character/wayfarer_orin.md) — `wayfarer_orin`
- [Vael](character/wayfarer_vael.md) — `wayfarer_vael`

### Machine

- [Abyssal Bathysphere](machine/vehicle_bathysphere.md) — `vehicle_bathysphere`
- [Dune Buggy](machine/vehicle_buggy.md) — `vehicle_buggy`
- [Tideferry](machine/vehicle_ferry.md) — `vehicle_ferry`
- [Core Rig](machine/vehicle_rig.md) — `vehicle_rig`
- [Glass Skiff](machine/vehicle_skiff.md) — `vehicle_skiff`
- [Sky Manta](machine/vehicle_sky.md) — `vehicle_sky`
- [Glasswing Sub](machine/vehicle_sub.md) — `vehicle_sub`

### Tool

- [Obsidian Pickaxe](tool/pickaxe_obsidian.md) — `pickaxe_obsidian`
- [Starter Forged Pickaxe](tool/pickaxe_starter.md) — `pickaxe_starter`
- [Hardened Steel Pickaxe](tool/pickaxe_steel.md) — `pickaxe_steel`
- [Titanium Pickaxe](tool/pickaxe_titanium.md) — `pickaxe_titanium`
- [Void-Forged Pickaxe](tool/pickaxe_void.md) — `pickaxe_void`
- [Blasting Charge](tool/tool_charge.md) — `tool_charge`
- [Seismic Drill](tool/tool_drill.md) — `tool_drill`
- [Flare Launcher](tool/tool_flare.md) — `tool_flare`
- [Spelunker's Grapple](tool/tool_grapple.md) — `tool_grapple`
- [Candela Lantern](tool/tool_lantern.md) — `tool_lantern`
- [Resonance Scanner](tool/tool_scanner.md) — `tool_scanner`

### Place

- [Molten Abyssal Core](place/cinder_core.md) — `cinder_core`
- [Ember Shelf](place/cinder_ember.md) — `cinder_ember`
- [Glasswater Grotto](place/cinder_grotto.md) — `cinder_grotto`
- [Hollow Lanterns](place/expedition_hollow.md) — `expedition_hollow`
- [Lost Meridian](place/expedition_meridian.md) — `expedition_meridian`
- [Verdant Reach](place/expedition_quarry.md) — `expedition_quarry`
- [Ashen Reach](place/island_ashen.md) — `island_ashen`
- [Redstone Canyon](place/island_canyon.md) — `island_canyon`
- [Frost Ridge](place/island_frost.md) — `island_frost`
- [Sunken Lake](place/island_lake.md) — `island_lake`
- [Gateway Meadow](place/island_meadow.md) — `island_meadow`
- [Mossback Highlands](place/island_mossback.md) — `island_mossback`
- [Whispering Pines](place/island_pines.md) — `island_pines`
- [Glasswater Deeps](place/place_glasswater_ocean.md) — `place_glasswater_ocean`
- [Skyreach](place/place_skyreach.md) — `place_skyreach`
- [Giant Kelp Forest](place/zone_kelp.md) — `zone_kelp`
- [Sunlit Reef](place/zone_reef.md) — `zone_reef`
- [Sunken Ruins](place/zone_ruins.md) — `zone_ruins`
- [Trench Wall](place/zone_trench.md) — `zone_trench`
- [Twilight Cliff](place/zone_twilight.md) — `zone_twilight`
- [Hydrothermal Vent](place/zone_vent.md) — `zone_vent`

### Structure

- [Harbor Dive Board](structure/structure_diveboard.md) — `structure_diveboard`
- [Ruin Elevator](structure/structure_elevator.md) — `structure_elevator`
- [Forge Dock](structure/structure_forgedock.md) — `structure_forgedock`
- [Reef Air-Dome](structure/structure_reeddome.md) — `structure_reeddome`
- [Tidewreck Research Station](structure/structure_research.md) — `structure_research`
- [Glasswing Sub Dock](structure/structure_subdock.md) — `structure_subdock`
- [Vent Cathedral](structure/structure_ventcathedral.md) — `structure_ventcathedral`
- [Volcanic Forge](structure/structure_volcanicforge.md) — `structure_volcanicforge`
