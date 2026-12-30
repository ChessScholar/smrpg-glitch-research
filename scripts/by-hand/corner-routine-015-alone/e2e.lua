-- the written steps with buttons and Resets only, no save states, no memory writes after the card is in. eyes = block height at 40:2364 (69 low .. 187 high)
load(rd(R_..'swap2.lua'))(); load(rd(R_..'rt.lua'))()
local R=function(a,b) return math.random(a,b) end
function eyesB(sd) local n=0; while memory.read_u16_le(0x2364,D)~=187 and n<200 do hold('Up',1); n=n+1 end; while memory.read_u16_le(0x2364,D)>=186 and n<260 do hold('Up',1); n=n+1 end; local w=math.max(0,math.floor(3+gauss()*sd+0.5)); if w>0 then hold('Up',w) end; hold('Up B',R(3,10)); for i=1,110 do hold('Up',1); if mode()==0xC3 then break end end; fa(170); return mode()==0xC3 end
function pick(s) nav(cursor(),s); fa(R(5,30)) end
function loadwait(s) pick(s); for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180+R(0,60)); LS=s end
function store(s) nav(LS,s); fa(R(0,20)); local used=first(s)~=255; press('A',2,45); if used then press('Up',2,20); press('A',2,200) else fa(160) end end
function corner() for try=1,6 do for i=1,120 do hold('Down',1); if room()~=337 then break end end; fa(R(130,170)); for i=1,200 do hold('Up',1); if room()==337 then break end end; fa(R(140,190))
  if room()==337 then hold('Up',R(7,16)); fa(R(2,15)); for _,k in ipairs{'Left','Up','Left','Up'} do hold(k,R(75,120)); fa(R(0,12)) end; if pos()=='32,104,0' then return try end end end; return nil end
function fix(s) loadwait(s); local c=corner(); if not c then P('no corner',pos(),room()); return end; local ok=eyesB(3); if ok then store(s) end; P('slot',s,'corner after',c,'jump ok',ok,cam(s)) ; plainreset() end
function cam(s) local b=(s-1)*0x800; local x=''; for _,a in ipairs{0x3D4,0x3D8,0x3D9,0x3E0,0x3E1} do x=x..string.format('%02X ',memory.read_u8(b+a,D)) end return x end
function lj(s,sd) pick(s); LS=s; local h=humanhop('one',sd); if h<0 then if eyesB(2) then h=memory.read_u8(0x2004,D) end end; return h end
function copy(t,sd) local h=lj(1,sd); store(t); P(' copy to slot',t,cam(t)); plainreset() end
function try(n,sd,lo,hi) local h=lj(2,sd); nav(2,1); fa(R(0,20)); local used=first(1)~=255; press('A',2,45); if used then press('Up',2,20) end; fa(R(0,30)); local oh=memory.read_u8(0x3D4,D); local t=lo+(hi-lo)*math.random(); local f,k=when2(t); rawreset(f,k); title(); local s1=first(1); local r
 if s1==255 then r='erased' else local sz,sw=memory.read_u8(0x3C2,D),math.floor(memory.read_u8(0x452,D)/4)%2; r=sz==4 and 'early' or (sw==1 and 'HIT' or 'late') end; P(' try',n,'heights old/new',string.format('%02X/%02X',oh,h%256),string.format('reset %.2f ms',t),r); return r end
function swapcheck(tag) loadwait(1); P(' loaded slot 1:',st()); press('X',3,100); shot(tag..'_menu'); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end; P(' Swap line',w8(0x91C+w8(0x928))==7); press('A',3,110); shot(tag..'_swap'); P(' members on the swap screen',w8(0x925)); for i=1,3 do press('B',2,70); if mode()~=0xC3 then break end end; fa(60) end
