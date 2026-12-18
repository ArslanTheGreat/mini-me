--!nonstrict
local HudLayout = {}

HudLayout.MIN_TOUCH = 44 -- px, the short side of any touch target
HudLayout.MAX_BUTTON = 56 -- px, so a tablet button does not become a slab
HudLayout.MARGIN = 12 -- px from any screen edge
HudLayout.GAP_MIN = 6
HudLayout.GAP_MAX = 12
HudLayout.BAR_SHARE = 0.96 -- the row uses the width up to this share, margins first
HudLayout.TOP_HEIGHT = 28
HudLayout.BANNER_HEIGHT = 34
-- The card is 72 x 130 px at 320 px wide, with 6 px of inner padding and 6 px between cards
-- (docs/CARD-UI-SPEC.md). The top 60 x 56 is her art and the footer under it is three rows: her name (two
-- lines, 16 px BuilderSansBold down to 13 so it is never cut), the rarity word at 12 px, the level at 12 px.
HudLayout.CARD_W = 72
HudLayout.CARD_H = 130
HudLayout.CARD_PAD = 6
HudLayout.CARD_GAP = 6
HudLayout.CARD_RADIUS = 8
HudLayout.CARD_NAME = 16
HudLayout.CARD_LINE = 12

-- The bag fits the screen (owner's word, 13 Dec 2026): 340 px is the ceiling and 12 px is kept on each
-- side, so a 320 px screen gets 296 px. Both close buttons are 100 x 26 and need room: 112 px is the floor.
HudLayout.BAG_MAX = 340
HudLayout.BAG_MARGIN = 12
HudLayout.BAG_CLOSE_W = 100
HudLayout.BAG_CLOSE_H = 26
HudLayout.BAG_MIN = HudLayout.BAG_CLOSE_W + 2 * 6

function HudLayout.bagWidth(screenWidth: number): number
	return math.max(HudLayout.BAG_MIN, math.min(HudLayout.BAG_MAX, screenWidth - HudLayout.BAG_MARGIN * 2))
end

-- 3 columns at 320 px wide, 4 at 360, 5 at 480: a row of n cards is n * 72 + (n - 1) * 6 px.
-- A card never draws under its design size, so a panel too narrow for 3 columns gets 2, not smaller cards
-- (owner's word, 13 Dec 2026: the card must not look smaller than it is).
function HudLayout.cardColumns(width: number): number
	if width >= 480 then
		return 5
	elseif width >= 360 then
		return 4
	elseif width >= HudLayout.CARD_W * 3 + HudLayout.CARD_GAP * 2 then
		return 3
	end
	return 2
end

-- the six bottom buttons, in the order Pyro agreed. Pass 169: MAP became RIDE, because the map is not built
-- and a bought mount needs a button a thumb reaches. The row keeps six, so every button stays 44 px.
HudLayout.BUTTONS = { "BAG", "GEMS", "PARTY", "RIDE", "SHOP", "SET" }

type Rect = { x: number, y: number, w: number, h: number }

local function rect(x: number, y: number, w: number, h: number): Rect
	return { x = x, y = y, w = w, h = h }
end

HudLayout.rect = rect

-- Pass 146: the NPC talk box. ONE box, one short line, and it sits in its own band: centred, clear above
-- the bottom bar, and far enough from the middle that the bag panel (340 x 260, centred) never touches it.
-- Pass 147: the talk box follows the bag's width rule - `min(340, screen - 24)` - and holds the shared
-- 100 x 26 close button, one name line and three short lines. At 320 px wide it is 296 px, like the bag.
HudLayout.TALK_H = 110
HudLayout.TALK_GAP = 8
HudLayout.TALK_MARGIN = 12
HudLayout.BAG_PANEL_H = 260 -- BagClient's PANEL_H

-- The guide card: the quest panel GuidanceHud draws at the left, 566 x 96 at (12, 214).
function HudLayout.guideRect()
	return rect(12, 214, 566, 96)
end

-- Round 15: the quest panel GuidanceHud draws for the current viewport. On narrow screens it stops
-- 6 px left of the right card column, so GuidanceHud and the edge cards never overlap at 320 px.
function HudLayout.guidePanel(vp)
	local width = math.min(566, math.max(180, vp.w - 24))
	local cardLeft = vp.w - HudLayout.MARGIN - HudLayout.CARD_W
	local cardRoom = cardLeft - HudLayout.ControlEdge - HudLayout.GAP_MIN
	if cardRoom >= 180 then
		width = math.min(width, cardRoom)
	end
	local h = if width < 460 then 114 else 96
	-- Round 16: on a short narrow portrait phone the guide stack sits higher so the two-row bar
	-- and the lifted health bar fit under it with no overlap.
	local maxY = if vp.w < 390 and vp.h > vp.w and vp.h < 620 then 193 else 214
	local y = math.max(12, math.min(maxY, vp.h - h - 12))
	return rect(HudLayout.ControlEdge, y, width, h)
end

-- The bag panel's rectangle, from the same numbers BagClient uses: the width fits the screen and the panel
-- stands in the middle of it.
function HudLayout.bagRect(vp, panelHeight: number)
	local w = HudLayout.bagWidth(vp.w)
	local h = math.max(1, panelHeight)
	return rect((vp.w - w) / 2, (vp.h - h) / 2, w, h)
end

-- The talk band: centred on the screen, its top edge 8 px above the bottom bar's top edge. If that band
-- would sit on the bag panel or the guide card, the box moves up above the guide card instead. If neither
-- band is clear (a 360 px tall screen is that tight), the first band is kept and the box hides while a
-- panel is open, which `TalkBox` does.
function HudLayout.talkBox(vp)
	local bar = HudLayout.bottomBar(vp)
	local w = math.min(HudLayout.BAG_MAX, vp.w - HudLayout.TALK_MARGIN * 2)
	local h = HudLayout.TALK_H
	local x = (vp.w - w) / 2
	local guide = HudLayout.guideRect()
	local bag = HudLayout.bagRect(vp, HudLayout.BAG_PANEL_H)
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	local first = rect(x, bar.row.y - HudLayout.TALK_GAP - h, w, h)
	-- the bars and the guide card are always on screen when they show, so they are the hard rule; the bag is
	-- a panel that opens and closes, so the box gives way to it instead of moving for it
	local hard = function(r)
		return HudLayout.crosses(r, guide) or HudLayout.crosses(r, top) or HudLayout.crosses(r, banner)
			or HudLayout.crosses(r, bar.row)
	end
	if not hard(first) and not HudLayout.crosses(first, bag) then
		return first
	end
	local second = rect(x, guide.y - HudLayout.TALK_GAP - h, w, h)
	if not hard(second) then
		return second
	end
	return first
end

-- Two rectangles touch or cross. A gap of exactly one pixel is clear. (`HudLayout.overlaps` is the older
-- list version further down, so this one is named for the pair it takes.)
function HudLayout.crosses(a, b): boolean
	return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
end

function HudLayout.viewport(width: number, height: number)
	local w = math.max(1, width)
	local h = math.max(1, height)
	return { w = w, h = h, short = math.min(w, h), long = math.max(w, h) }
end

-- A display name for anything the HUD prints. No raw instance name ever reaches the screen:
-- `HG_Pickaxe` -> `Pickaxe`, `Starter_pick` -> `Starter pick`, `Party [Q]` -> `Party`.
function HudLayout.displayName(instanceName: string?): string
	local text = tostring(instanceName or "")
	-- drop a trailing key hint like " [Q]" before anything else, so it never survives the strip
	text = string.gsub(text, "%s*%[[^%]]*%]%s*$", "")
	text = string.gsub(text, "^HG_", "")
	text = string.gsub(text, "_", " ")
	text = string.gsub(text, "%s+", " ")
	text = string.gsub(text, "^%s+", "")
	text = string.gsub(text, "%s+$", "")
	if text == "" then
		return "Item"
	end
	return string.upper(string.sub(text, 1, 1)) .. string.sub(text, 2)
end

-- Pixel geometry shared by the HUD, inventory and Studio regression test.
HudLayout.SafeTop = 40
HudLayout.CoreTop = 64
HudLayout.MenuWidth = 208
HudLayout.MenuHeight = 58
HudLayout.StripGap = 2
HudLayout.InlineTag = 6
HudLayout.HistoryGap = 2
HudLayout.MineWidth = 54
HudLayout.MineHeight = 44
HudLayout.StickRatio = .5
HudLayout.QuestMax = 150
HudLayout.NoticeMin = 54
HudLayout.Edge = 6
HudLayout.Font = 11
HudLayout.Line = 14
HudLayout.NoticeSeconds = .8
HudLayout.NoticeShrink = .3
HudLayout.NoticeFont = 16
HudLayout.NoticeRows = 2
HudLayout.NoticeRowHeight = 13
HudLayout.NoticeRise = .32
HudLayout.NoticeLand = .88
HudLayout.NoticeClearance = 1
HudLayout.NoticeCrossFont = 12
HudLayout.NoticeInset = 2
HudLayout.NoticeLayer = 6
HudLayout.NoticeHeight = 24
HudLayout.QuestHeight = 54
HudLayout.QuestShare = .44
HudLayout.ClearShare = .60
HudLayout.Coverage = .25
HudLayout.MaxStrip = 378
HudLayout.HealthWidth = 52
HudLayout.FinalWidth = 44
HudLayout.ChipMax = 96
-- Pass 200: the three quiet corner groups the owner marked on his phone.
--   Top left: the currency strip. Four slots, 52 x 24 each, 4 px apart, two short rows.
--   Top centre: NEXT, one 28 px line, at most 55% of the width.
--   Top right: FINAL and PICK, 44 x 44 each, 6 px apart, pinned 12 px from the right edge.
-- CoreUISafeInsets puts our origin under the Roblox top bar, so TopPad is measured from under the
-- bar. CoreBar is that bar's height on a phone, for a ScreenGui that still ignores it.
HudLayout.TopPad = 8
HudLayout.ChipW = 52
HudLayout.ChipH = 24
HudLayout.ChipGap = 4
HudLayout.ChipCols = 2
HudLayout.ChipSlots = 4
HudLayout.ControlSize = 44
HudLayout.ControlGap = 6
HudLayout.ControlEdge = 12
HudLayout.StripShare = .55
HudLayout.StripClear = 6
HudLayout.CoreBar = 36
HudLayout.Icon = 14
HudLayout.Radius = 8
HudLayout.CrestRange = 16
HudLayout.ScanInterval = .5
HudLayout.Outline = 1
HudLayout.FaceScale = .75
HudLayout.GuideLine = 44
HudLayout.HeadHeight = 40
HudLayout.BagHeight = 104
HudLayout.InventoryColumns = 2
HudLayout.FloatingCards = false
HudLayout.WellHeader = 55
HudLayout.WellText = 11
HudLayout.WellSlot = 84
HudLayout.ButtonIcon = 26
HudLayout.IconTop = 2
HudLayout.BadgeTop = 5
HudLayout.BadgeHeight = 18
HudLayout.LabelPad = 6
HudLayout.LabelBottom = 15
HudLayout.KeyRadius = 12
HudLayout.PulseTime = .1
HudLayout.TagSize = 10
HudLayout.TagCount = 10
HudLayout.TagGap = 6
HudLayout.Units = {"","K","M","B","T","Q"}
function HudLayout.bottomBar(vp, count: number?)
	local n = count or #HudLayout.BUTTONS
	-- Round 14: 44 px buttons with a 5 px gap, left aligned, so the row ends before the phone
	-- JumpButton at the right edge and stays clear of the thumbstick above it.
	local gap, h = 5, HudLayout.MIN_TOUCH
	local w = h
	-- Round 16: on a narrow phone the six-button row runs under the Roblox JumpButton. Two rows of
	-- three sit in the gap between the thumbstick art and the jump button instead, clear of both.
	if n == #HudLayout.BUTTONS and vp.w < 390 and vp.h >= 380 then
		local cols = 3
		local rowGap = 5
		local stickEnd = 51
		local jumpLeft = math.max(stickEnd + w, vp.w - 95)
		local blockW = cols*w + (cols-1)*gap
		local blockH = 2*h + rowGap
		local bx = math.floor(stickEnd + ((jumpLeft - stickEnd) - blockW) / 2)
		local by = math.floor(vp.h - 4 - blockH)
		local buttons = {}
		for i = 1, n do
			local col = (i - 1) % cols
			local row = math.floor((i - 1) / cols)
			buttons[i] = rect(bx + col*(w+gap), by + row*(h+rowGap), w, h)
		end
		return {row=rect(bx,by,blockW,blockH),buttons=buttons,side=h,shortSide=h,gap=gap,twoRow=true}
	end
	local width = n*w+(n-1)*gap
	local x,y = HudLayout.Edge, vp.h-HudLayout.Edge-h
	local buttons = {}
	for i=1,n do buttons[i]=rect(x+(i-1)*(w+gap),y,w,h) end
	return {row=rect(x,y,width,h),buttons=buttons,side=h,shortSide=h,gap=gap,twoRow=false}
end

function HudLayout.plan(vp,topInset)
	local H = HudLayout
	local e,g,t = H.Edge,H.GAP_MIN,H.MIN_TOUCH
	-- the bottom container keeps its proved width
	local w = math.max(2*t+2*g+H.FinalWidth,math.min(vp.w-2*e,H.MaxStrip))
	local base = (tonumber(topInset) or 0) + H.TopPad
	-- top left: the currency strip, one tight group 12 px in and 8 px under the bar
	local rows = math.ceil(H.ChipSlots/H.ChipCols)
	local resources = rect(H.ControlEdge,base,
		H.ChipCols*H.ChipW+(H.ChipCols-1)*H.ChipGap,
		rows*H.ChipH+(rows-1)*H.ChipGap)
	local chips = {}
	for n = 1,H.ChipSlots do
		local dx,dy = H.chipSlot(n)
		chips[n] = rect(resources.x+dx,resources.y+dy,H.ChipW,H.ChipH)
	end
	-- top right: FINAL then PICK, one row, pinned to the right edge
	local controlsW = H.FinalWidth+H.ControlGap+H.ControlSize
	local final = rect(vp.w-H.ControlEdge-controlsW,base,H.FinalWidth,H.ControlSize)
	local pick = rect(final.x+H.FinalWidth+H.ControlGap,base,H.ControlSize,H.ControlSize)
	-- top centre: NEXT, one line, centred on the screen, never touching either group
	local left = resources.x+resources.w+H.StripClear
	local right = final.x-H.StripClear
	local span = math.max(0,right-left)
	local stripW = math.min(math.floor(vp.w*H.StripShare),span)
	local top = rect(math.clamp(math.floor((vp.w-stripW)/2),left,math.max(left,right-stripW)),base,stripW,H.TOP_HEIGHT)
	-- the bottom band, unchanged
	local bar = H.bottomBar(vp)
	local x = math.floor((vp.w-w)/2)
	local qx = x+t+g
	-- Round 16: the two-row phone bar moves its row rect up; keep the base line above the single row.
	local baseY = vp.h-e-t-g
	local stick=rect(x,baseY-t,t,t)
	local quest = rect(qx,baseY-H.QuestHeight,math.min(H.QuestMax,math.floor(w*H.QuestShare),w-3*t-4*g-H.NoticeMin),H.QuestHeight)
	local guide = rect(qx+quest.w+g,baseY-t,t,t)
	local nx = guide.x+t+g
	local jump=rect(x+w-t,baseY-t,t,t)
	local notice = rect(nx,baseY-H.NoticeHeight,jump.x-g-nx,H.NoticeHeight)
	local bag = rect(qx,vp.h-e-H.BagHeight,w-2*(t+g),H.BagHeight)
	local mine=rect(nx,baseY-H.MineHeight,H.MineWidth,H.MineHeight)
	local above=guide.y-H.NoticeRowHeight-H.NoticeClearance-g-H.MineHeight
	if bar.twoRow then
		-- Round 16: clear of the jump button and the two-row bar, above the lifted health bar.
		local healthTop = vp.h - 145
		mine = rect(vp.w - H.MARGIN - H.MineWidth, healthTop - g - H.MineHeight, H.MineWidth, H.MineHeight)
		above = mine.y - g - H.NoticeHeight
		notice = rect(mine.x, above, H.MineWidth, H.NoticeHeight)
	end
	local shared=above<vp.h*(1+H.ClearShare)/2
	if not shared then mine.y=above end
	local header=rect(x,base+H.TOP_HEIGHT+H.StripGap,w,H.HeadHeight)
	return {top=top,inline=false,mine=mine,shared=shared,pick=pick,final=final,health=chips[4],
		resources=resources,chips=chips,quest=quest,guide=guide,stick=stick,jump=jump,notice=notice,
		bar=bar,bag=bag,header=header,menu=rect(0,0,0,0),base=base,w=vp.w,h=vp.h}
end
function HudLayout.tag(p,index)
	local H=HudLayout
	return rect(p.top.x+H.Edge+index*(H.TagSize+H.TagGap),p.top.y+p.top.h+H.TagGap,H.TagSize,H.TagSize)
end

function HudLayout.historyRow(q,index)
	local H=HudLayout
	return rect(q.x+H.QuestInset,q.y+(index-1)*H.NoticeRowHeight,q.w-2*H.QuestInset,H.NoticeRowHeight)
end

function HudLayout.noticeText(message,width,px)
	local function fits(text)
		return game:GetService("TextService"):GetTextSize(text,px,Enum.Font.BuilderSansBold,Vector2.new(math.huge,math.huge)).X<=width
	end
	local text=message:gsub("%s+"," ")
	local first=text:match("^(%S+)%s+.-·") or text:match("^(%S+)%s+.- %- ")
	if first and fits(first) then return first end
	if fits(text) then return text end
	local short=text:gsub("^No pickaxe equipped$","No pickaxe")
	if not fits(short) then short=short:gsub("^No pickaxe$","No pick") end
	short=short:gsub("(%d) Shards","%1 ◆"):gsub("^Purchased ","Bought ")
	if fits(short) then return short end
	local amount=short:match("%+[%d,]+%s*◆") or short:match("%+[%d,]+")
	if amount and fits(amount) then return amount end
	if short:match("^Bought ") and fits("Bought") then return "Bought" end
	for word in short:gmatch("%S+") do
		if word:match("%w") and fits(word) then return word end
	end
	return "Info"
end

-- The guide sits between the two endpoints. Rise inside the notice lane,
-- cross above the guide, then settle into the vacant first history row.
function HudLayout.noticeFrame(p, progress, docked)
	local H = HudLayout
	local from, card = p.notice, p.quest
	local function ease(a,b)
		local u = math.clamp((progress-a)/(b-a),0,1)
		return u*u*(3-2*u)
	end
	local up = ease(0,H.NoticeRise)
	local across = ease(H.NoticeRise,H.NoticeLand)
	local down = ease(H.NoticeLand,1)
	local scale = (H.NoticeFont+(H.NoticeCrossFont-H.NoticeFont)*up+(H.Font-H.NoticeCrossFont)*across)/H.NoticeFont
	local width = from.w*scale
	local height = from.h+(H.NoticeRowHeight-from.h)*up
	if docked then
		-- The ore control owns the free slot on short phones. Use the two
		-- history rows as one origin until the new line has shrunk to fit.
		local cx=card.x+card.w/2
		local x=cx+(1-across)*(card.w-2*H.QuestInset-from.w)/2
		return rect(x-width/2,card.y,width,height),scale
	end
	local x = from.x+from.w/2
	local crest = p.guide.y-H.NoticeRowHeight-H.NoticeClearance
	local y = from.y+(crest-from.y)*up+(card.y-crest)*down
	return rect(x+(card.x+card.w/2-x)*across-width/2,y,width,height),scale
end

function HudLayout.topBar(vp)
	return HudLayout.plan(vp).top
end
function HudLayout.place(obj,r)
	obj.AnchorPoint=Vector2.zero
	obj.Position=UDim2.fromOffset(r.x,r.y)
	obj.Size=UDim2.fromOffset(r.w,r.h)
end

-- Pass 200: corner groups are pinned with an AnchorPoint, so a tablet or a tall phone keeps them in
-- their corner. The left group measures from the left edge, the right group from the right edge, and
-- the objective strip from its own centre.
function HudLayout.pinLeft(obj,r)
	obj.AnchorPoint=Vector2.new(0,0)
	obj.Position=UDim2.fromOffset(r.x,r.y)
	obj.Size=UDim2.fromOffset(r.w,r.h)
end
function HudLayout.pinRight(obj,r,width)
	obj.AnchorPoint=Vector2.new(1,0)
	obj.Position=UDim2.new(1,-(width-(r.x+r.w)),0,r.y)
	obj.Size=UDim2.fromOffset(r.w,r.h)
end
function HudLayout.pinCentre(obj,r)
	obj.AnchorPoint=Vector2.new(.5,0)
	obj.Position=UDim2.fromOffset(r.x+r.w/2,r.y)
	obj.Size=UDim2.fromOffset(r.w,r.h)
end

-- The offset of one currency chip inside the top-left group, in slots of ChipW x ChipH.
function HudLayout.chipSlot(index)
	local H=HudLayout
	local col=(index-1)%H.ChipCols
	local row=math.floor((index-1)/H.ChipCols)
	return col*(H.ChipW+H.ChipGap),row*(H.ChipH+H.ChipGap)
end
function HudLayout.bind(gui,draw)
	-- Pass 200: CoreUISafeInsets, so nothing ever slides under the Roblox top bar or a notch. With
	-- IgnoreGuiInset off, y = 0 is the first clear row under that bar.
	gui.IgnoreGuiInset=false
	gui.ScreenInsets=Enum.ScreenInsets.CoreUISafeInsets
	local service=game:GetService("GuiService")
	local function update()
		draw(HudLayout.plan(HudLayout.viewport(gui.AbsoluteSize.X,gui.AbsoluteSize.Y)))
	end
	local signal=service:GetPropertyChangedSignal("TopbarInset"):Connect(update)
	gui.Destroying:Connect(function() signal:Disconnect() end)
	gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(update)
	update()
end

-- The red banner used to float mid-screen. It now hangs off the bottom edge of the top bar, never wider
-- than the bar, so it reads as part of the top strip.
function HudLayout.banner(vp)
	local top = HudLayout.topBar(vp)
	local height = if vp.short < 420 then 28 else HudLayout.BANNER_HEIGHT
	-- the strip keeps its left end for the inline hint, so the two never sit on each other
	local inset = math.min(86, top.w * 0.22) + 8
	return rect(top.x + inset, top.y + top.h + 6, top.w - inset, height)
end

-- TOO FAR is a small inline hint. It shares the banner strip, on the left, so neither one sits in the
-- middle of the screen and the view stays clear.
function HudLayout.hint(vp)
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	return rect(top.x, banner.y + 4, math.min(86, top.w * 0.22), banner.h - 8)
end

-- Cards at the right edge: a margin from the edge, a gap between cards, and only as many as fit above
-- the bottom bar. The list never clips off the screen.
function HudLayout.edgeCards(vp, count: number)
	local margin = HudLayout.MARGIN
	local gap = 10
	local bottom = HudLayout.bottomBar(vp).row.y - gap
	local banner = HudLayout.banner(vp)
	local top = banner.y + banner.h + gap
	local room = math.max(0, bottom - top)
	local fit = math.max(0, math.floor((room + gap) / (HudLayout.CARD_H + gap)))
	local n = math.min(count, fit)
	local rects: { Rect } = {}
	for i = 1, n do
		rects[i] = rect(vp.w - margin - HudLayout.CARD_W, top + (i - 1) * (HudLayout.CARD_H + gap),
			HudLayout.CARD_W, HudLayout.CARD_H)
	end
	return rects
end

function HudLayout.intersects(a: Rect, b: Rect): boolean
	return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
end

-- Every pair of visible rectangles that overlap. The HUD gate calls this over every element it drew.
function HudLayout.overlaps(rects: { Rect })
	local found = {}
	for i = 1, #rects do
		for j = i + 1, #rects do
			if HudLayout.intersects(rects[i], rects[j]) then
				table.insert(found, { i, j })
			end
		end
	end
	return found
end

-- The middle band is the space between the top strip and the bottom row. It must be empty: nothing may
-- be drawn there, and this returns the share of the screen width that is clear across the band.
function HudLayout.middleBand(vp, elements: { Rect }?)
	local strip = HudLayout.banner(vp)
	local row = HudLayout.bottomBar(vp).row
	-- the band starts under the banner strip: the top bar and the banner are chrome, not the view
	local bandTop = strip.y + strip.h
	local band = rect(0, bandTop, vp.w, math.max(0, row.y - bandTop))
	local covered = {}
	for _, r in ipairs(elements or {}) do
		if HudLayout.intersects(r, band) then
			local lo = math.max(r.x, band.x)
			local hi = math.min(r.x + r.w, band.x + band.w)
			if hi > lo then
				table.insert(covered, { lo = lo, hi = hi })
			end
		end
	end
	table.sort(covered, function(a, b) return a.lo < b.lo end)
	local empty = 0
	local cursor = band.x
	for _, span in ipairs(covered) do
		if span.lo > cursor then
			empty += span.lo - cursor
		end
		cursor = math.max(cursor, span.hi)
	end
	if band.x + band.w > cursor then
		empty += band.x + band.w - cursor
	end
	-- the widest clear run in the band, and the clear share of the central half of the screen
	local widest = 0
	local runStart = band.x
	for _, span in ipairs(covered) do
		widest = math.max(widest, span.lo - runStart)
		runStart = math.max(runStart, span.hi)
	end
	widest = math.max(widest, band.x + band.w - runStart)

	local centreLo = band.x + band.w * 0.25
	local centreHi = band.x + band.w * 0.75
	local blocked = 0
	for _, span in ipairs(covered) do
		local lo = math.max(span.lo, centreLo)
		local hi = math.min(span.hi, centreHi)
		if hi > lo then
			blocked += hi - lo
		end
	end
	return {
		rect = band,
		emptyShare = if vp.w > 0 then widest / vp.w else 1,
		centreClear = if (centreHi - centreLo) > 0 then 1 - blocked / (centreHi - centreLo) else 1,
		intruders = #covered,
	}
end

-- The share of the central half of the screen that no element covers. It must be 1: nothing in the
-- middle, whether it is chrome or a world tag.
function HudLayout.centreClear(vp, elements: { Rect }?)
	local band = HudLayout.middleBand(vp)
	local seen = {}
	for _, r in ipairs(elements or {}) do
		local lo = math.max(r.x, vp.w * 0.375)
		local hi = math.min(r.x + r.w, vp.w * 0.625)
		if hi > lo and r.y < band.rect.y + band.rect.h and r.y + r.h > band.rect.y then
			table.insert(seen, { lo = lo, hi = hi })
		end
	end
	table.sort(seen, function(a, b) return a.lo < b.lo end)
	local blocked = 0
	local cursor = vp.w * 0.375
	for _, span in ipairs(seen) do
		local lo = math.max(span.lo, cursor)
		if span.hi > lo then
			blocked += span.hi - lo
			cursor = math.max(cursor, span.hi)
		end
	end
	local span = vp.w * 0.25
	return if span > 0 then math.max(0, 1 - blocked / span) else 1
end

-- A world tag (the rarity pill) is clamped into the play area and hidden when it would land on a
-- reserved panel. That is how COMMON stops covering a tooltip: the tag stays on its own seam.
function HudLayout.clampTag(vp, x: number, y: number, tagW: number, tagH: number, reserved: { Rect }?): Rect?
	local top = HudLayout.topBar(vp)
	local row = HudLayout.bottomBar(vp).row
	local lo = math.max(HudLayout.MARGIN, top.y + top.h + 4)
	local hi = math.min(vp.h - HudLayout.MARGIN - tagH, row.y - tagH - 4)
	local r = rect(
		math.clamp(x - tagW / 2, HudLayout.MARGIN, vp.w - HudLayout.MARGIN - tagW),
		math.clamp(y - tagH, lo, math.max(lo, hi)),
		tagW,
		tagH)
	for _, panel in ipairs(reserved or {}) do
		if HudLayout.intersects(r, panel) then
			return nil
		end
	end
	-- a tag in the clear middle is refused: the central quarter of the band is the player's view
	local band = HudLayout.middleBand(vp)
	local centre = rect(band.rect.x + band.rect.w * 0.375, band.rect.y, band.rect.w * 0.25, band.rect.h)
	if band.rect.h > 0 and HudLayout.intersects(r, centre) then
		return nil
	end
	return r
end

HudLayout.Radix=1000
HudLayout.Precision=10
HudLayout.Flash=.25
HudLayout.Refresh=2
HudLayout.StatusWidth=48
HudLayout.QuestInset=4
HudLayout.QuestTitle=16
HudLayout.QuestBody=22
HudLayout.CardHeight=106
HudLayout.PillY=56
HudLayout.PanelHeight=292
HudLayout.JumpGap=6
return HudLayout
