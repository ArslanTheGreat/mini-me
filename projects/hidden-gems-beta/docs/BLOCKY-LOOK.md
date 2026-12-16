# Blocky look - stock R6 body with public catalog classic clothing

The player look is a **stock Roblox R6 blocky body** dressed with two **public Roblox catalog
classic clothing** assets. No custom texture upload is needed. No fake body parts are welded on. No
glove or shoe blocks are painted onto the body. No fake hair is added.

## The two chosen assets

| Garment | Catalog name | Asset ID | Type | What it gives the look |
| --- | --- | --- | --- | --- |
| Shirt | **Guitar Tee with Black Jacket** | `4047884046` | Classic **Shirt** (AssetTypeId 11) | near-black jacket with a teal tee showing at the chest |
| Pants | **Black Jeans with White Shoes** | `398633812` | Classic **Pants** (AssetTypeId 12) | dark denim trousers with light shoes |

Both are made by Roblox, are free, and are listed on the public catalog.

## How I checked the assets

I checked each asset with Roblox's public web APIs and the public catalog page:

1. **Asset type and public sale.** `https://economy.roblox.com/v2/assets/<id>/details` returned
   `AssetTypeId` 11 for `4047884046` (Shirt) and 12 for `398633812` (Pants). Both rows returned
   `IsForSale: true`, `PriceInRobux: 0`, and `Creator.Name: "Roblox"`.
2. **Classic 2D clothing, not layered.** `https://assetdelivery.roblox.com/v1/asset/?id=<id>`
   returned a Roblox XML asset whose root item is `class="Shirt"` for `4047884046` and
   `class="Pants"` for `398633812`, each with a `ShirtTemplate` or `PantsTemplate` content URL.
   Layered clothing is a different asset type and does not use these classic template properties.
3. **Public catalog listing.** `https://www.roblox.com/catalog/4047884046` and
   `https://www.roblox.com/catalog/398633812` both returned HTTP 200 with the names above. The
   catalog search details for the shirt also returned `assetType: 11` and `priceStatus: "Free"`.

## How the look is applied

1. The place ships a real stock R6 `StarterCharacter` (`src/world/StarterCharacter.rbxmx`, seven
   parts, six stock `Motor6D` joints, `Humanoid.RigType = R6`) and
   `StarterPlayer.LoadCharacterAppearance = false`.
2. On every spawn and respawn (`CharacterAdded`), `src/server/BlockyBody.luau` reads the player's
   own `HumanoidDescription` with `Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)`.
   The player's own head, skin tone and real accessories stay on that description.
3. `withBlockyLook` writes the two catalog IDs onto that description: `Shirt` (torso and arms) and
   `Pants` (torso and legs). It clears the player's T-shirt graphic when the shirt ID is used, so
   the teal chest shows. It writes no other field.
4. `Humanoid:ApplyDescription(desc)` dresses the stock R6 body. If a loaded body is not R6,
   `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` builds stock R6 from
   the same description and swaps it in. The module never writes a part size, colour, weld or joint
   (`Motor6D`), so the stock R6 sizes and joints stay.

## Fallback to the player's own clothes

Each catalog ID is checked before it is used. `classicAssetOk` calls
`MarketplaceService:GetProductInfo(assetId, Enum.InfoType.Asset)` and accepts the ID only when
Roblox returns the matching classic clothing type (`11` for Shirt, `12` for Pants). If the call
fails, the asset is missing or deleted, or the type is wrong, that slot is not written and the
player keeps their own shirt or pants. A successful check is cached; a failed check is retried on
the next spawn.

If `Humanoid:ApplyDescription` still fails with our IDs, `BlockyBody` retries with the player's own
description (`descriptionWithLook(..., false)`), so the player's own clothes come back. If that also
fails, it builds stock R6 from the player's own description. The two slots are independent: a
failed shirt does not remove a working pants asset.

## Config keys

The one config table is `projects/hidden-gems-beta/src/shared/BlockyLook.luau`
(`ReplicatedStorage.Shared.BlockyLook`):

| Key | Value | Meaning |
| --- | --- | --- |
| `shirtAssetId` | `4047884046` | Classic Shirt asset ID (torso + arms) |
| `pantsAssetId` | `398633812` | Classic Pants asset ID (torso + legs) |
| `shirtFile` | `assets/look/shirt-blocky-kid.png` | drawn reference texture, not uploaded |
| `pantsFile` | `assets/look/pants-blocky-kid.png` | drawn reference texture, not uploaded |

`Config.BLOCKY_BODY.enabled` stays the one switch for the body watcher. Do not put the IDs in
`Config.luau`; that file is read-only on Boofy's side.

## Reference textures

The drawn PNGs in `projects/hidden-gems-beta/assets/look/` are **reference art only**:

| File | Size | Use |
| --- | --- | --- |
| `shirt-blocky-kid.png` | 1024 x 512 | reference shirt, torso + both arms on the classic template layout |
| `pants-blocky-kid.png` | 1024 x 512 | reference pants, torso + both legs on the classic template layout |

They show the look we matched in the catalog. **Nothing is uploaded from these files.** The
generator draws them with Python's standard library:

```
python3 projects/hidden-gems-beta/scripts/make_blocky_look.py
```

## Nothing to upload

The two catalog assets already exist on Roblox. The look appears in Play after the updated
`BlockyLook` and `BlockyBody` scripts are saved or published to the place. **No new asset needs to
be uploaded.**
