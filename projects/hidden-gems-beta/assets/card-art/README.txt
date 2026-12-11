Card art lives here, one file per girl, named with her roster id: sable.jpg, orla.jpg, mica.jpg.
Roblox cannot read a file from disk, so each finished file needs an image id before the game can draw it:
save the file in Studio (Asset Manager, Images) and put the id in CardArt.artIds, one line per girl.
Until an id is there, the card falls back to the drawn portrait it uses today. Nothing breaks either way.
