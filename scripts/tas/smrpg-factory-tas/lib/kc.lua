LOG=R_..'logs\\'
function f3(a,b) local s={}; for i=1,#a do if a:byte(i)~=b:byte(i) then s[#s+1]=string.format('%04X:%02X>%02X',0x7040+i-1,a:byte(i),b:byte(i)) end end; return #s>0 and table.concat(s,' ') or 'nothing' end
function flags() local t={}; for i=0x3040,0x31FF do t[#t+1]=string.char(memory.read_u8(i,D)) end; return table.concat(t) end
function loc() return w8(0x9E5) end
function tab(r) return string.format('%04X',w8(0x3000+2*r)+256*w8(0x3001+2*r)) end
function tabs() local t={}; for _,r in ipairs{0x57,0x5B,0x1DC,0x1DD,0x1DE,0x1DF,0x1C5} do t[#t+1]=string.format('%X=%s',r,tab(r)) end; return table.concat(t,' ') end
function where_() return string.format('room %03X %s pos %s mode %02X map stop %d f%d',room(),party(),pos(),mode(),loc(),emu.framecount()) end
-- save 016 again in slot 1, then 015 over it with a reset at instruction n. No save states, no writes
function makeCard(wo,wn,n) loadslot(1); P(' loaded 016:',where_()); approach(); fa(wo); hopBlock(); move(1); press('A',2,45); press('Up',2,20); press('A',2,200)
 local o=memory.read_u8(0x3D4,D); on(); loadslot(2); P(' loaded 015:',where_()); approach(); fa(wn); wr(LOG..'old1.bin',sl(1)); hopBlock(); move(1); press('A',2,45); press('Up',2,20) return o end
function finishCard(n) resetNow(n); local s=sl(1); P(' reset at',n,'| slot 1',good(1) and 'sum ok' or 'SUM BAD','party',hexs(s,0x3C2,6),'swap bit',math.floor(s:byte(0x453)/4)%2,'3D4',string.format('%02X',s:byte(0x3D5))); return s end
function hexs(s,a,n) local t='' for i=1,n do t=t..string.format('%02X',s:byte(a+i)) end return t end
H=2; G=8  -- rhythm: frames held, frames between presses
function pp(k,n,w) for i=1,(n or 1) do press(k,H,w or G) end end
-- X, choose Swap. SWN = presses of Down to reach the Swap command (fixed number, found once)
function openSwap(find) press('X',2,110); local k=0; if find then while w8(0x91C+w8(0x928))~=7 and k<12 do press('Down',2,14); k=k+1 end; P(' Down presses to Swap',k) else for i=1,SWN do press('Down',2,14) end end; press('A',2,110) end
-- the claim's two swaps, counted presses only
function twoSwaps(tag) pp('Right'); pp('Down',224); local a=w8(0x92A); pp('Left',1,12); pp('A',1,14); pp('Right',1,12); pp('Up',55); local b=w8(0x92A); pp('A',1,45)
 pp('Down',58); local c=w8(0x92A); pp('Left',1,12); pp('A',1,14); pp('Right',1,12); pp('Up',52); local d=w8(0x92A); if tag then shot(tag) end; pp('A',1,45); P(' cursor rows',a,b,c,d,'(claim 224 169 227 175)'); for i=1,3 do press('B',2,70); if mode()~=0xC3 then break end end; fa(60); P(' after swaps',where_(),'coins',coins(),'table',tabs()) end
function noSwaps() for i=1,3 do press('B',2,70); if mode()~=0xC3 then break end end; fa(60); P(' menu closed, no swap',where_()) end
VV={{'Up',0,-1},{'Down',0,1},{'Left',-1,0},{'Right',1,0},{'Up Left',-1,-.5},{'Up Right',1,-.5},{'Down Left',-1,.5},{'Down Right',1,.5}}
SIDE={'Up Left','Down Right','Up Right','Down Left','Left','Right','Up','Down'}
-- same greedy walk as the claim's walk.py, buttons only
function walk(x,y,tol,lim) local r0=room(); local n,stuck,side=0,false,0; while n<(lim or 400) and room()==r0 and mode()==0xC0 do local px,py=xy(); local dx,dy=x-px,y-py; if math.abs(dx)<=(tol or 6) and math.abs(dy)<=(tol or 6) then return true end
 local best,d=-1e9,nil; for _,v in ipairs(VV) do local q=(v[2]*dx+v[3]*dy)/math.sqrt(v[2]^2+v[3]^2); if q>best then best=q; d=v[1] end end
 if stuck then d=SIDE[side%8+1]; side=side+1 end; local k=stuck and 16 or 6; hold(d,k); n=n+k; local qx,qy=xy(); stuck=(math.abs(qx-px)+math.abs(qy-py)<2) and not stuck end; return room()~=r0 end
function leaveInn() hold('Down',70); fa(120); walk(400,740); if mode()~=0xC3 then hold('Down',40); hold('Down Left',30) end; fa(240); P(' left town',where_()) end
function map(s) for d in s:gmatch('.') do local k=({R='Right',U='Up',L='Left',D='Down',A='A'})[d]; hold(k,4); fa(d=='A' and 200+G or 110+G) end; P(' map',s,'-> stop',loc(),'mode',string.format('%02X',mode())) end
-- A on a map stop, then wait until Mario can walk (thread flags clear)
function enter(maxn,talk) hold('A',3); for i=1,(maxn or 60) do fa(15); if mode()==0xC0 and i>8 then local x,y=xy(); if ir(0x16C)%2==0 and ir(0x113)~=0 then break end; if talk then press('A',2,6+G) end end end; fa(60) end
function outBy(d) hold(d,60); fa(200) end
SWN=6
-- whole chain from power-on: buttons, counted presses, one reset. No save states, no memory writes. swap=false is the control
function fullChain(id,wo,wn,n,h,g,swap) H=h; G=g; local f0=emu.framecount(); P('RUN',id,'waits',wo,wn,'reset',n,'hold',h,'gap',g,swap and 'WITH swaps' or 'CONTROL, no swaps','| start frame',f0); P(' card:',card())
 local o=makeCard(wo,wn,n); local s=finishCard(n); wr(LOG..'card_'..id..'.bin',s); P(' 3D4 of the 016 save',string.format('%02X',o)); loadslot(1); P(' loaded slot 1:',where_(),'coins',coins()); if room()~=0x151 or good(1)==false then P(' MISS'); return end
 local F=flags(); openSwap(); if swap then twoSwaps() else noSwaps() end; leaveInn(); map('RAR'); enter(60); P(' Rose Town:',where_(),'7070',string.format('%02X',memory.read_u8(0x3070,D))); outBy('Down Left'); fa(60); P(' flags:',f3(F,flags()))
 if not swap then savestate.save(IO..'CT.State') end; map('RURRRAULUAU'); shot('c_'..id..'_a'); enter(60,true); for i=1,60 do if ir(0x16C)%2==0 and mode()==0xC0 then break end; press('A',2,G+6) end; P(' entered:',where_()); shot('c_'..id..'_b'); outBy('Down Left'); fa(60); map('U'); shot('c_'..id..'_c'); enter(60); P(' FINAL',where_(),'7070',string.format('%02X',memory.read_u8(0x3070,D)),room()==0x15E and 'FACTORY' or 'not the Factory'); shot('c_'..id..'_d'); P(' flags:',f3(F,flags())); P(' frames',emu.framecount()-f0) end
-- every map stop that can be reached from here with buttons (uses save states, only for the "can't get there" check)
function stops() local q={memorysavestate.savecorestate()}; local seen={[loc()]=true}; local n=1; while #q>0 do local s=table.remove(q,1)
 for d in ('RULDA'):gmatch('.') do memorysavestate.loadcorestate(s); local k=({R='Right',U='Up',L='Left',D='Down',A='A'})[d]; hold(k,4); fa(d=='A' and 200 or 110); if mode()==0xC3 and not seen[loc()] and room()==R0 then seen[loc()]=true; q[#q+1]=memorysavestate.savecorestate() end end; memorysavestate.removestate(s) end
 local t={}; for k in pairs(seen) do t[#t+1]=k end; table.sort(t); return table.concat(t,' ') end
