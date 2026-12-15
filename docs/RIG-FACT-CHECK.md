# RIG FACT CHECK - which body does BETA use?
Read only. No body edit, no game code. One call to answer whether the rig is R6 or R15.
## 1. The one read (Edit mode)
Run this exact one-liner in the Studio command bar; it prints one line:
```lua
local c=game:GetService("StarterPlayer"):FindFirstChild("StarterCharacter"); local h=c and c:FindFirstChildOfClass("Humanoid"); local p={} for _,n in ipairs({"UpperTorso","LowerTorso","LeftUpperArm","RightUpperArm","Torso","Left Arm","Right Arm"}) do p[n]=tostring(c~=nil and c:FindFirstChild(n)~=nil) end print("RIG",h and h.RigType,"UpperTorso",p["UpperTorso"],"LowerTorso",p["LowerTorso"],"LeftUpperArm",p["LeftUpperArm"],"RightUpperArm",p["RightUpperArm"],"Torso",p["Torso"],"Left Arm",p["Left Arm"],"Right Arm",p["Right Arm"])
```
## 2. Where to run it
- **Edit mode:** `StarterPlayer.StarterCharacter` (the line above).
- **Play mode (if easy):** run the same line with `local c=game:GetService("Players").LocalPlayer.Character` instead of the `StarterPlayer` lookup.
- **Truth for gameplay:** the live player's character in Play. `StarterPlayer.StarterCharacter` is only the spawn template.
## 3. How to read the result
- **R6:** `RigType` is `Enum.RigType.R6`; `Torso`, `Left Arm`, `Right Arm` are `true`; `UpperTorso`, `LowerTorso`, `LeftUpperArm`, `RightUpperArm` are `false`.
- **R15:** `RigType` is `Enum.RigType.R15`; `UpperTorso`, `LowerTorso`, `LeftUpperArm`, `RightUpperArm` are `true`; `Torso`, `Left Arm`, `Right Arm` are `false`.
- **If R15:** crouch and prone still use the same `Humanoid.HipHeight` numbers (0.2 and 0.1) and keep knees and elbows straight; Master's stock R6 rule is not met, so the body question goes back to Master before any pose code.
## 4. What we do with the answer
Nothing yet: record the line in `docs/WHERE-WE-ARE.md` and `plans/STATE-2026-12-14.md`, tell Master, and only then decide. The door question on `BOARD-BOOFY.md` stays open and visible.
## 5. Do not
Do not change the rig, `BlockyBody.luau`, the starter character, the body scripts or the look. Do not add a new body or switch R6/R15. No build, no publish.
