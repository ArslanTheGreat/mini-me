-- Two hands on one rigid R6 pick. Positions are torso-relative. Curve timing
-- comes from PickaxeSwing's existing clock, never from a second damage timer.
local Pose = {}
local rad, sin, cos = math.rad, math.sin, math.cos
local V = Vector3.new
local X,Y,Z = Vector3.xAxis,Vector3.yAxis,Vector3.zAxis

-- frame, shaft elevation, lateral angle, hand lift, chest yaw, lean, crouch, bank.
-- The short stop at 7 makes contact legible before the head carries through.
local keys = {
	{0,   32, -22, -.24, -18,  -1, .00, 0},
	{2,   73, -31,  .30,  -2,   4, .01, 4},
	{4,  110, -27,  .83,  19,   9, .00, 8},
	{4.7,103, -26,  .86,  14,   7, .00, 7},
	{5.8, 61, -17,  .58,  -3,  -3, .04, 3},
	{7,  -14,  -2, -.32, -23, -12, .14,-3},
	{7.7,-17,   0, -.36, -25, -13, .16,-4},
	{9,  -11,   6, -.25, -26, -11, .12,-4},
	{12, -28,  26, -.53, -39,  -8, .09,-7},
	{15, -11,  22, -.44, -31,  -4, .04,-3},
	{18,  24,  -3, -.28, -20,   0, .00, 0},
	{20,  32, -22, -.24, -18,  -1, .00, 0},
}
local function smooth(t)
	t = math.clamp(t,0,1)
	return t*t*(3-2*t)
end
local function slope(i,col)
	if i<=1 or i>=#keys then return 0 end
	local a,b,c=keys[i-1],keys[i],keys[i+1]
	local u,v=(b[col]-a[col])/(b[1]-a[1]),(c[col]-b[col])/(c[1]-b[1])
	if u*v<=0 then return 0 end
	return 2*u*v/(u+v)
end
local function sample(f,stage)
	local i=1
	while i<#keys-1 and f>keys[i+1][1] do i+=1 end
	local a,b=keys[i],keys[i+1]
	local d=b[1]-a[1]
	local t=math.clamp((f-a[1])/d,0,1)
	local function value(col)
		return a[col]+(b[col]-a[col])*smooth(t)+d*t*(1-t)*((1-t)*slope(i,col)-t*slope(i+1,col))
	end
	local side = if stage==2 then -.94 elseif stage==3 then 1.13 else .82
	local sweep=value(3)*side
	local yaw=-21+(value(5)+21)*side
	-- Keep the supporting hand forward on the reverse diagonal.
	if stage==2 then yaw=math.clamp(yaw,-42,14) end
	local pitch=rad(value(2))
	local tilt=rad(sweep)
	local shaft=V(sin(tilt),sin(pitch)*cos(tilt),-cos(pitch)*cos(tilt))
	local blade=V(0,-cos(pitch),-sin(pitch))
	local chest=CFrame.new(0,-value(7),0)*CFrame.Angles(0,rad(yaw),0)*CFrame.Angles(rad(value(6)),0,rad(value(8)*side))
	return shaft,blade,value(4),chest
end

local function ribbon(handle)
	local trail=handle:FindFirstChild("HG_HarvestArc")
	if trail and trail:IsA("Trail") and trail.Attachment0 and trail.Attachment1 then
		trail.Enabled=false
		trail:Clear()
		return trail
	end
	local function anchor(name,x)
		local p=Instance.new("Attachment")
		p.Name=name
		p.Position=V(handle.Size.X*x,0,0)
		p.Parent=handle
		return p
	end
	local t=Instance.new("Trail")
	t.Name="HG_HarvestArc"
	t.Enabled=false
	t.Attachment0=anchor("HG_BladeEdge",-.475)
	t.Attachment1=anchor("HG_BladeHeel",-.335)
	t.FaceCamera=true
	t.Lifetime=.145
	t.MinLength=.025
	t.LightEmission=.8
	t.LightInfluence=0
	t.Color=ColorSequence.new(Color3.fromRGB(255,246,200),Color3.fromRGB(109,224,246))
	t.Transparency=NumberSequence.new({
		NumberSequenceKeypoint.new(0,.07),NumberSequenceKeypoint.new(.46,.48),NumberSequenceKeypoint.new(1,1)})
	t.WidthScale=NumberSequence.new(1,0)
	t.Parent=handle
	return t
end

function Pose.begin(character,tool,right,root,startC0)
	local handle=tool:FindFirstChild("Handle")
	local grip=character:FindFirstChild("HGGrip",true)
	local left=character:FindFirstChild("Left Shoulder",true)
	if not (root and handle and grip and left and left:IsA("Motor6D") and grip:IsA("Motor6D")
		and grip.Part0==right.Part1 and grip.Part1==handle and right.Part0==left.Part0) then return end
	return {tool=tool,root=root,left=left,right=right,grip=grip,base=root.C0,
		r0=startC0 or right.C0,l0=left.C0,g0=grip.C0,trail=ribbon(handle)}
end

-- Both R6 arms are rigid. Solve the common circle of the two shoulder reaches
-- after translating the off-hand socket by the distance between grips.
local function arm(socket,hand)
	local up=(socket-hand).Unit
	local back=X:Cross(up)
	if back.Magnitude<.01 then back=Z end
	local right=up:Cross(back.Unit).Unit
	return CFrame.fromMatrix(hand+up*.88,right,up)
end

function Pose.apply(p,f,stage)
	local r,l,g=p.right,p.left,p.grip
	if not (p.tool.Parent and g.Part1 and r.Parent and l.Parent and g.Parent and p.root.Parent) then return end
	local axis,blade,lift,chest=sample(f,stage)
	local weight=smooth(f/3.6)*smooth((20-f)/6)
	local root=p.root
	local targetRoot=chest*root.C1*root.Transform:Inverse()
	root.C0=p.base:Lerp(targetRoot,weight)
	local torso=(root.C0*root.Transform*root.C1:Inverse()).Rotation
	local dir=torso:VectorToObjectSpace(axis)
	local edge=torso:VectorToObjectSpace(blade)
	local spacing=math.clamp(g.Part1.Size.X*.31,.78,1.08)
	local a,b=V(1.29,.50,0),V(-1.29,.50,0)
	local delta=b-dir*spacing-a
	local normal=delta.Unit
	local reach=math.max(1.54,delta.Magnitude*.5+.075)
	local radius=math.sqrt(math.max(0,reach*reach-delta:Dot(delta)*.25))
	local towards=V(0,lift,-1)
	local center=(a+b)*.5+(towards-normal*towards:Dot(normal)).Unit*radius
	local rear,front=center-dir*(spacing*.5),center+dir*(spacing*.5)
	local right=arm(a,rear)
	local left=arm(b,front)
	local h=CFrame.fromMatrix(rear,-dir,edge:Cross(-dir),edge)
	-- Cancel the current stock tool pose in joint space. The carry and walk
	-- writers own the arms again as this layer blends out.
	r.C0=p.r0:Lerp(right*r.C1*r.Transform:Inverse(),weight)
	l.C0=p.l0:Lerp(left*l.C1*l.Transform:Inverse(),weight)
	g.C0=p.g0:Lerp(right:ToObjectSpace(h)*g.Transform:Inverse(),weight)
	p.trail.Enabled=f>=4.15 and f<8.6
end

function Pose.finish(p)
	if p.trail.Parent then p.trail.Enabled=false end
	if p.left.Parent then p.left.C0=p.l0 end
	if p.grip.Parent then p.grip.C0=p.g0 end
	if p.right.Parent then p.right.C0=p.r0 end
end
return Pose
