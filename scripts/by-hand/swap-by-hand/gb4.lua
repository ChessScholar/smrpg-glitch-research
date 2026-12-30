-- walk back to the way out by eye: steer toward points, hop now and then; new random waits until no fight starts
math.randomseed(SD or 5); local W={{157,139},{160,188},{217,182},{290,184},{325,205},{338,240},{285,266},{220,270},{165,305},{112,322},{102,334}}
local function y_() return memory.read_u16_le(0x2002,D)/16 end
local w0=os.time(); local best=0; OKB=false
while os.time()-w0<42 and not OKB do savestate.load(IO..FROM); fa(math.random(0,60)); local p=1; local stuck=0
 while p<=#W do local t=W[p]; local ax,ay=X(),y_(); local k=''; if ay>t[2]+3 then k='Up' elseif ay<t[2]-3 then k='Down' end; if ax>t[1]+4 then k=k..' Left' elseif ax<t[1]-4 then k=k..' Right' end; if k=='' then p=p+1; stuck=0 else hold(k..' Y',2); stuck=stuck+1; if stuck>90 then if best<p then best=p; P('stuck at',p,pos()) end break end end; if math.random()<0.004 then hold(k..' B',10) end; if mode()~=0xC0 then break end end
 if mode()==0xC3 then OKB=true elseif p>#W then for i=1,8 do hold('Down Left',6); if mode()==0xC3 then OKB=true break end end end; if best<p then best=p; P('reached',p,pos(),mode()) end end
if OKB then fa(150); P('out',st()); shot('q1'); savestate.save(IO..TO) end
