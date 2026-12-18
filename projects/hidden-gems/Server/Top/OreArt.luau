local E=require(game.ReplicatedStorage.Shared.Config).economy
local A=E.oreArt
local Art={}
local function validGrade(q)
	if type(q) ~= "number" or q ~= q or q == math.huge or q == -math.huge then
		return 1
	end
	return math.clamp(math.floor(q), 1, #E.quality)
end
function Art.dress(m,t,q)
	q=validGrade(q)
	if not (t and t:IsA("BasePart")) then return function() end end
	if typeof(m) ~= "Instance" then return function() end end
	local rock
	for _,p in m:GetDescendants() do
		if p:IsA("BasePart") then
			if p.Material==Enum.Material.Neon then p.Material=Enum.Material.Glass end
			if p.Parent==m and p~=t and p.Transparency<1 then
				if p.Material==Enum.Material.Slate then rock=p
				else p.Transparency=1 p.CanCollide=false p.CanQuery=false end
			end
		end
	end
	rock=rock or t
	local collision=rock.CanCollide
	if E.fragments[q]==0 then rock.Size*=Vector3.new(1,A.lowHeight,1) end
	local cf=rock.CFrame
	local pos=rock.Position+Vector3.yAxis*rock.Size.Y*A.inset
	local visible={}
	if rock~=t then
		rock.Color=A.rock
		visible[rock]=rock.Transparency
	end
	local function piece(name,size,frame,color,material)
		local p=Instance.new("Part")
		p.Name=name
		p.Anchored=true
		p.CanCollide=false
		p.CanTouch=false
		p.CanQuery=false
		p.Material=material
		p.Size=size
		p.CFrame=frame
		p.Color=color
		p.Parent=m
		visible[p]=0
		return p
	end
	local high=q==#E.quality
	local n=A.crystals[q]
	local tint=A.tints[q]
	local h=A.heights[q]
	local w=A.width
	local base=CFrame.new(pos)*cf.Rotation
	for i=1,n do
		local a=math.pi*2*i/n
		local offset=if n==1 then 0 else w
		local f=CFrame.new(pos)*CFrame.Angles(0,a,0)*CFrame.new(offset,0,0)*CFrame.Angles(0,0,-A.slope)
		local height=h*(1-A.slope*(i%2))
		local color=if high and i==n then A.gold else tint
		piece("Vein",Vector3.new(w,height,w),f*CFrame.new(0,height*A.inset,0),color,Enum.Material.Glass)
		piece("Facet",Vector3.one*w,f*CFrame.new(0,height*(A.inset+0.5),0)*CFrame.Angles(A.tipAngle,0,A.tipAngle),color,Enum.Material.Glass)
	end
	local low=E.fragments[q]==0
	local mat=if low then Enum.Material.Grass else Enum.Material.Glass
	local foot=piece("Mineral",rock.Size*Vector3.new(1,A.slope,1),base*CFrame.new(0,if low then 0 else -rock.Size.Y*A.baseDrop,0),if low then A.moss else tint,mat)
	foot.Shape=Enum.PartType.Ball
	local light=Instance.new("PointLight")
	light.Color=if high then A.gold else tint
	light.Range=A.range
	light.Brightness=A.glow
	light.Parent=t
	if q==#E.quality-1 then
		game.TweenService:Create(light,TweenInfo.new(A.pulse/2,Enum.EasingStyle.Sine,Enum.EasingDirection.InOut,-1,true),{Brightness=A.dim}):Play()
	end
	local emitter,hum
	if q>=#E.quality-1 then
		emitter=Instance.new("ParticleEmitter")
		emitter.Texture=if high then "rbxasset://textures/particles/smoke_main.dds" else "rbxasset://textures/particles/sparkles_main.dds"
		emitter.Color=ColorSequence.new(tint)
		emitter.Size=NumberSequence.new(if high then w else A.moteSize)
		emitter.Rate=A.moteRate
		emitter.Lifetime=NumberRange.new(A.life)
		emitter.Speed=NumberRange.new(A.speed)
		emitter.Acceleration=if high then Vector3.zero else Vector3.yAxis*A.drip
		emitter.Parent=t
		if high then
			require(script.Parent.BetaServer.MineAir).hum(t,"vault",tint)
			hum=t:FindFirstChild("Hum")
		end
	end
	return function(on)
		for p,alpha in visible do p.Transparency=if on then alpha else 1 end
		rock.CanCollide=on and collision
		light.Enabled=on and not low
		if emitter then emitter.Enabled=on end
		if hum then hum.Playing=on end
	end
end
return Art