-- Factory skip without a post-Bowser save: walker and steps. Buttons only, unless a function says otherwise
load(rd(R_..'lib\\maps.lua'))()
function evb() return ir(0x16C)%16 end
function inb() return ir(0x42)==1 and ir(0x60)==1 end
function idle() return evb()==0 and ir(0x115)==0 and ir(0x180)==1 and mode()==0xC0 and not inb() end
function settle(n) for k=0,(n or 3000) do if idle() or mode()==0xC3 then return k end; hold(k%24<2 and 'A' or '',1) end return -1 end
function fxy() local x,y,z=xy(); return math.floor(x),math.floor(y),math.floor(z) end
function route(rm,fx,fy,cells,avoid,up) local f=FL[rm]; local a,ba=nil,1e9; for i in pairs(f) do local d=math.abs(CX[i]-fx)+2*math.abs(CY[i]-fy); if d<ba or (d==ba and i<a) then ba=d; a=i end end
 local goal={}; for _,c in ipairs(cells) do goal[IX[c[1]*1000+c[2]]]=true end; local q,pv,h={a},{[a]=-1},1; local e
 while h<=#q do local i=q[h]; h=h+1; if goal[i] then e=i break end; for _,j in ipairs(NB[i]) do if not pv[j] and not (avoid and avoid[j]) and (f[j] or goal[j]) and (f[j] or 0)-(f[i] or 0)<=(up or 8) then pv[j]=i; q[#q+1]=j end end end
 if not e then return nil end; local p={}; while e~=-1 do table.insert(p,1,e); e=pv[e] end; return p end
-- walk to a cell, then push in direction `push` until the room changes or a script starts
function go(cells,o) o=o or {}; local r=room(); if not FL[r] then return 'no map for '..r end; local x,y=fxy(); local p=route(r,x,y,cells,o.avoid,o.up); if not p then return 'no path' end; local f=FL[r]; local pc; local run=o.run and ' Y' or ''
 for _,c in ipairs(p) do local gx,gy=CX[c],CY[c]; local hop=pc and (f[c] or 0)-(f[pc] or 0)>8; pc=c; local ok
  for k=0,(hop and 200 or 70)-1 do if mode()==0xC3 then return 'map' end; if room()~=r then return 'room '..room() end; if evb()~=0 then return 'event '..(ir(0x16E)+256*ir(0x16F)) end; if inb() then return 'battle' end
   local x,y,z=fxy(); if math.abs(x-gx)<=3 and math.abs(y-gy)<=2 then ok=true break end
   local d=(gx<x-1 and 'Left ' or gx>x+1 and 'Right ' or '')..(gy<y-1 and 'Up' or gy>y+1 and 'Down' or ''); if hop and z<f[c]-4 and k%60<24 then d=d..' B' elseif hop and z<f[c]-4 and k%60>=45 then d='' end
   hold(d~='' and d..run or '',1) end; if not ok then return 'stuck at '..pos()..' before '..CX[c]..','..CY[c] end end
 for d in (o.push or ''):gmatch('[^,]+') do for k=1,14 do hold(d..run,1); if mode()==0xC3 then return 'map' end; if room()~=r then return 'room '..room() end; if evb()~=0 then return 'event '..(ir(0x16E)+256*ir(0x16F)) end end end
 return 'arrived' end
function fight() for t=0,20000 do if idle() then return t end; hold(t%24<3 and 'A' or '',1) end return -1 end
-- the claim's reset step, same frame counts as its geno.lua
function resetStep(wo,wn,n) P(' card',card()); tofield('Left'); P(' 015 loaded',where_()); fa(wo); hopBlock(); fa(50); press('A',2,45); press('Up',2,20); hold('A',2); fa(200); P(' 015 saved again, 3D4',memory.read_u8(0x3D4,D))
 on(); tofield('Right'); P(' 009 loaded',where_()); fa(wn); hopBlock(); fa(50); press('Left',3,30); press('A',2,45); press('Up',2,20); if n==0 then return end
 hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''})
 local s=sram(0,0x8000); P(' reset at',n,good(1) and 'sum ok' or 'SUM BAD','party',hexs(s,0x3C2,6),'3D4',s:byte(0x3D5)); local ref=rd(R_..'..\\smrpg-disproof-runs\\JP_real_reset_009_over_015.srm'); P(' slot 1 same bytes as the claim file:',yn(s:sub(1,0x7FE)==ref:sub(1,0x7FE))); return s end

function leave(d) for k=1,200 do hold(d,1); if mode()==0xC3 or ir(0x115)~=0 then break end end; fa(300); return mode()==0xC3 end
function mv(s) for d in s:gmatch('.') do hold(({R='Right',U='Up',L='Left',D='Down',A='A'})[d],d=='A' and 3 or 6); fa(d=='A' and 300 or 150) end return loc() end
HOLES={{240,914},{272,850},{400,850},{368,754}}
function avoidHoles(rad) local a={}; for i in pairs(FL[101]) do for _,h in ipairs(HOLES) do if math.abs(CX[i]-h[1])+2*math.abs(CY[i]-h[2])<rad then a[i]=true end end end return a end
function mash(cond,n,per) for k=0,n do if cond() then return k end; hold(k%(per or 24)<2 and 'A' or '',1) end return -1 end
function joinBowser() P('  first scene over',mash(idle,4000)); P('  to the door',go({{7,112}}),pos()); for _,d in ipairs{'Up','Right','Up Right'} do if evb()~=0 or flag(0x7043,0)==1 then break end; hold(d,12); hold('A',3); fa(6) end
 P('  talked, over after',mash(function() return flag(0x7043,0)==1 and evb()==0 end,1500,20)); P('  walk back',go({{3,114}})); P('  Bowser joined, Swap command on after',mash(function() return flag(0x7062,2)==1 end,9000)); fa(200); P('  party',party())
 hold('A',3); fa(60); hold('Down',3); fa(20); hold('A',3); fa(30); local menu=false; for k=0,9000 do if mode()==0xC3 then menu=true end; if evb()==0 and ir(0x180)==1 and mode()~=0xC3 then break end; fa(1) end; fa(60); P('  scene over, tutorial menu seen',yn(menu),where_()) end
-- one whole run from power-on: buttons, counted presses, one reset. No save states, no memory writes. swap=false is the control
function nsChain(id,n,h,g,extra,swap) H=h; G=g; local f0=emu.framecount(); local X=function() fa(extra) end; P('RUN',id,'reset',n,'hold',h,'gap',g,'extra idle',extra,swap and 'WITH swaps' or 'CONTROL, no swaps','| start frame',f0)
 local s=resetStep(39,69,n); wr(LOG..'nscard_'..id..'.bin',s); tofield(nil); P(' loaded slot 1:',where_(),'LV',w8(0x1F800)); if room()~=0x5F or good(1)==false then P(' MISS'); return end; X()
 local r=go({{9,48}},{push='Up'}); settle(); X(); r=r..', '..go({{1,19}},{push='Up'}); fa(60); settle(); X(); r=r..', '..go({{7,54}},{push='Up'}); fa(300); P(' Rose Town:',r,where_()); if mode()~=0xC3 then P(' STUCK'); return end
 for d in ('DLLALA'):gmatch('.') do mv(d) end; fa(300); P(' Booster Pass 1:',where_()); X()
 r=go({{19,25}},{up=40}); fa(200); settle(); P(' Booster Pass 2:',r,where_()); X()
 r=go({{14,91}},{avoid=avoidHoles(40),up=40,run=true,push='Up Right,Up,Right'}); fa(350); P(' out:',r,where_()); if mode()~=0xC3 then P(' STUCK'); return end; mv('L'); mv('A'); fa(300); X()
 joinBowser(); X(); P(' left the tower',yn(leave('Down Left'))); mv('R'); mv('R'); P(' stop',loc()); mv('A'); fa(300); X(); r=go({{14,85}}); for _,d in ipairs{'Up Right','Up','Right','Up Right','Up'} do for k=1,50 do if room()~=108 then break end; hold(d,1) end end; fa(120); P(' Moleville inn:',r,where_()); if room()~=337 then P(' STUCK'); return end; X()
 local F=flags(); openSwap(); if swap then twoSwaps() else noSwaps() end; leaveInn(); map('RAR'); enter(60); P(' Rose Town:',where_(),'7070',string.format('%02X',memory.read_u8(0x3070,D))); outBy('Down Left'); fa(60); P(' flags:',f3(F,flags()))
 if not swap then savestate.save(IO..'NCT.State') end; map('RURRRAULUAU'); shot('n_'..id..'_a'); enter(60,true); for i=1,60 do if ir(0x16C)%2==0 and mode()==0xC0 then break end; press('A',2,G+6) end; P(' entered:',where_()); shot('n_'..id..'_b'); outBy('Down Left'); fa(60); map('U'); shot('n_'..id..'_c'); enter(60); P(' FINAL',where_(),room()==0x15E and 'FACTORY' or 'not the Factory'); shot('n_'..id..'_d'); P(' flags:',f3(F,flags())); P(' frames',emu.framecount()-f0) end
