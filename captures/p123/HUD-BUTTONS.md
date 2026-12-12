# p123 - BETA HUD buttons and pickaxe, in Play

Read-only diagnosis through the hub bridge. BETA place `102583151469622`, session `ad08a4a4-b86f-4ad8-9203-de108bdc0a36`. Play was started, a player spawned (`Mundane_Lion`), and nothing was edited or saved.

**Viewport: 2554 x 1192 pixels (the window is 2554 wide, 1192 high).** Every position and size below is in pixels from the top-left of the screen, and `AbsolutePosition` already includes the topbar inset.

## Counts

| Count | Value |
| --- | --- |
| Total buttons | 30 |
| Visible buttons | 28 |
| Buttons fully off screen | 0 |
| Buttons partly off screen | 1 |
| Buttons under another element | 23 |

`GuiButton` covers `TextButton` and `ImageButton`; no plain `GuiButton` is used. A button counts as under another element when another visible GuiObject that is not its parent or child is drawn above it and covers its centre point.

## ScreenGuis under PlayerGui

| ScreenGui | Enabled | DisplayOrder | ZIndexBehavior | IgnoreGuiInset |
| --- | --- | --- | --- | --- |
| `Freecam` | true | 0 | Global | false |
| `SnipeHud` | true | 0 | Global | false |
| `RushHud` | true | 0 | Global | false |
| `VillageReveal` | true | 0 | Global | true |
| `HG_Hud` | true | 5 | Global | true |
| `BETA_Loadout` | true | 0 | Global | true |
| `MineLifeHud` | true | 0 | Global | false |
| `HG_Pick` | true | 7 | Global | true |
| `BETA_HUD` | true | 0 | Global | false |
| `GuideHud` | true | 0 | Global | false |
| `HG_Moves` | true | 6 | Global | true |
| `WalletHud` | true | 0 | Sibling | false |
| `DeepWellGui` | true | 5 | Global | false |
| `ProximityPrompts` | true | 0 | Global | true |
| `GearGui` | true | 6 | Global | false |
| `GirlCards` | true | 0 | Sibling | true |

## Buttons

| # | Full path | Class | Visible | Screen enabled | Position | Size | ZIndex | On screen | Under | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `SnipeHud/BottomRow/BAG` | TextButton | true | true | 2422,10 | 56,56 | 1 | inside | SnipeHud.Tags |  |
| 2 | `SnipeHud/BottomRow/SET` | TextButton | true | true | 2486,10 | 56,56 | 1 | inside | SnipeHud.Tags |  |
| 3 | `SnipeHud/HG_Bag/CARDS` | TextButton | true | true | 1119,497 | 316,56 | 1 | inside | SnipeHud.HG_Settings.TextLabel |  |
| 4 | `SnipeHud/HG_Bag/BOARD` | TextButton | true | true | 1119,561 | 316,56 | 1 | inside | GirlCards.Collection.Scroll |  |
| 5 | `SnipeHud/HG_Bag/TextButton` | TextButton | true | true | 1227,643 | 100,26 | 1 | inside | GirlCards.Collection.Scroll | CLOSE |
| 6 | `SnipeHud/HG_Settings/Quality` | TextButton | true | true | 1303,545 | 120,40 | 1 | inside | GirlCards.Collection.Scroll | HIGH |
| 7 | `SnipeHud/HG_Settings/TextButton` | TextButton | true | true | 1227,599 | 100,26 | 1 | inside | GirlCards.Collection.Scroll | CLOSE |
| 8 | `DeepWellGui/Banner/Close` | TextButton | true | true | 1491,369 | 64,64 | 1 | inside | SnipeHud.Tags | X |
| 9 | `DeepWellGui/Banner/PULL x1` | TextButton | true | true | 1001,615 | 264,62 | 1 | inside | SnipeHud.Tags | PULL x1 |
| 10 | `DeepWellGui/Banner/PULL x10   450` | TextButton | true | true | 1289,615 | 264,62 | 1 | inside | SnipeHud.Tags | PULL x10   450 |
| 11 | `DeepWellGui/Banner/CollectionTab` | TextButton | true | true | 1001,691 | 200,40 | 1 | inside | SnipeHud.Tags | COLLECTION |
| 12 | `DeepWellGui/Reveal` | TextButton | false | true | 0,0 | 2554,1134 | 1 | inside | SnipeHud.Tags |  |
| 13 | `DeepWellGui/Reveal/Frame/Gear` | TextButton | true | true | 1109,710 | 336,34 | 1 | inside | SnipeHud.Tags | GEAR |
| 14 | `DeepWellGui/Bulk` | TextButton | false | true | 0,0 | 2554,1134 | 1 | inside | SnipeHud.Tags |  |
| 15 | `GearGui/GearPanel/TextButton` | TextButton | true | true | 2500,430 | 28,28 | 1 | inside | SnipeHud.Tags | X |
| 16 | `GearGui/GearPanel/Frame/TextButton` | TextButton | true | true | 2198,460 | 96,30 | 1 | inside | SnipeHud.Tags | Mica Vale |
| 17 | `GearGui/GearPanel/Frame/TextButton` | TextButton | true | true | 2300,460 | 96,30 | 1 | inside | SnipeHud.Tags | Pippa Posy |
| 18 | `GearGui/GearPanel/TextButton` | TextButton | true | true | 2198,714 | 162,34 | 1 | inside | SnipeHud.Tags | EQUIP BEST |
| 19 | `GearGui/GearPanel/TextButton` | TextButton | true | true | 2366,714 | 160,34 | 1 | inside | SnipeHud.Tags | TAKE ALL OFF |
| 20 | `GearGui/GearPanel/Frame/TextButton` | TextButton | true | true | 2444,519 | 74,22 | 1 | inside | SnipeHud.Tags | FIT |
| 21 | `GearGui/GearPanel/Frame/TextButton` | TextButton | true | true | 2444,581 | 74,22 | 1 | inside | SnipeHud.Tags | FIT |
| 22 | `GearGui/GearPanel/Frame/TextButton` | TextButton | true | true | 2444,643 | 74,22 | 1 | inside | SnipeHud.Tags | FIT |
| 23 | `GirlCards/Collection/Filters/Filter ALL` | TextButton | true | true | 16,4 | 84,32 | 32 | inside | - | ALL |
| 24 | `GirlCards/Collection/Filters/Filter Ember` | TextButton | true | true | 106,4 | 84,32 | 32 | inside | - | EMBER |
| 25 | `GirlCards/Collection/Filters/Filter Tide` | TextButton | true | true | 376,4 | 84,32 | 32 | inside | - | TIDE |
| 26 | `GirlCards/Collection/Filters/Filter Verdant` | TextButton | true | true | 556,4 | 84,32 | 32 | inside | - | VERDANT |
| 27 | `GirlCards/Collection/Filters/Filter Gale` | TextButton | true | true | 196,4 | 84,32 | 32 | inside | - | GALE |
| 28 | `GirlCards/Collection/Filters/Filter Umbra` | TextButton | true | true | 466,4 | 84,32 | 32 | inside | - | UMBRA |
| 29 | `GirlCards/Collection/Filters/Filter Radiant` | TextButton | true | true | 286,4 | 84,32 | 32 | inside | - | RADIANT |
| 30 | `GirlCards/Collection/Scroll/Tier Rough/Grid/Card slot mica/TextButton` | TextButton | true | true | 12,1066 | 132,198 | 1 | partly-off | GirlCards.Collection.Scroll.Tier Rough.Grid.Card slot mica.Frame.Card.Picture |  |

## The pickaxe

Measured in Play, on the client, from the tool the game builds with `ReplicatedStorage.Shared.Pickaxe.build("timber")`:

| Fact | Value |
| --- | --- |
| Tool name in the backpack at spawn | `Starter Pickaxe` (seen once, then gone) |
| Tool name from the builder | `P123 Pickaxe probe` (renamed for the probe) |
| Handle | `Part`, 0.13 x 3.30 x 0.13 studs, attribute `HandleKind = block` |
| MeshPart | **none anywhere in the tool; `MeshId` does not exist** |
| Measured visual size of the tool | 0.29 x 3.34 x 1.34 studs |
| Head | `Part`, 0.29 x 0.40 x 1.10 studs |
| Tip | `Part`, 0.22 x 0.14 x 0.29 studs |
| Collar | `Part`, 0.18 x 0.13 x 0.18 studs |
| Grip | `CFrame.new(0, 0.75, 0) * Angles(-9°, 0, 0) * CFrame.new(0, 0, -0.10)` |
| `ReplicatedStorage.ToolMeshes` | **absent**, so the mesh path in the builder never runs |
| Tools held at the moment of the check | 0, the HUD says `No pickaxe equipped` |
| Tools in the backpack | 2: `HG_Tool_sack` (handle 1.16 x 3.30 x 1.16) and `HG_Tool_lantern` (handle 3.30 x 2.89 x 1.24) |
| `StarterPack` | empty |
| `StarterGear` | empty, absent for the player |
| Second tool that looks like a sledgehammer | `HG_Tool_sack`: a 3.3 stud block handle with a 0.52 x 0.62 x 0.40 body, fabric material, no mesh. It is in the backpack, not in `StarterPack` or `StarterGear`, so a script gives it |

The builder scales the authored metre shape by `TARGET_STUDS / 1.15` (3.3 studs on the longest axis). The source says a script cannot write `MeshPart.MeshId`, so a block pickaxe is built instead and the mesh is only used if a template exists in `ReplicatedStorage.ToolMeshes`. That folder is not there at run time, so every pickaxe is four blocks.

## What this method cannot see

- Whether the owner's own client has a different state; this is one session at one moment.
- Anything drawn by a script into an image asset that never becomes a GuiObject.
- Whether a button responds to a tap: no click was sent.
