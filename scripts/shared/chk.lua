-- checker's own helpers (the walking functions come from the claim's early.lua)
function nav(k,n) if k then press(k,3,30) end end
function yn(b) return b and 'yes' or 'no' end
function info(t) P(t,'| room',room(),'pos',pos(),'| max FP',w8(0x1F8B2),'FP',w8(0x1F8B1),'coins',coins(),'items',hex(0x1F882,8),'key',hex(0x1F89F,3),'| box bit 3D81.2',(math.floor(memory.read_u8(0x3D81,D)/4))%2) end
function slot(i) local b=(i-1)*0x800; return memory.read_u8(b,D),memory.read_u8(b+0xB2,D) end
function on() joypad.set({Power=true}); emu.frameadvance() end
-- pick slot i in the save menu / file select from the reported default, by reading nothing: keys are given
function saveTo(keys,over) hopBlock(); for k in (keys or ''):gmatch('%S+') do press(k,3,30) end; press('A',2,over and 45 or 200); if over then press('Up',2,20) end end
JP=(gameinfo.getromname():lower():find('us')==nil)
-- keys from the slot the cursor starts on (last used slot, card byte 7FE) to the wanted one
function move(want) local c=memory.read_u8(0x7FE,D); want=want-1; if c>3 then c=0 end
 if JP then if c%2~=want%2 then press(want%2==1 and 'Right' or 'Left',3,30) end; if math.floor(c/2)~=math.floor(want/2) then press(want>=2 and 'Down' or 'Up',3,30) end
 else while c<want do press('Down',3,30); c=c+1 end; while c>want do press('Up',3,30); c=c-1 end end end
function sl(i) return sram((i-1)*0x800,0x7FE) end
function good(i) local s=sl(i); local t=0; for j=1,0x7FC do t=t+s:byte(j) end; return s:byte(1)~=255 and (0xFFFF-t%65536)==s:byte(0x7FD)+256*s:byte(0x7FE) end
function desc(i) local s=sl(i); if s:byte(1)==255 then return i..':empty' end return string.format('%d:LV%d maxFP %d coins %d place %02X %s',i,s:byte(1),s:byte(0xB3),s:byte(0xB0)+256*s:byte(0xB1),s:byte(0x4D0),good(i) and 'sum ok' or 'SUM BAD') end
function card() local t={}; for i=1,4 do t[i]=desc(i) end; return table.concat(t,' ; ') end
-- save menu: want = slot. full save, answers the overwrite question when the slot is in use
function save(want) local used=memory.read_u8((want-1)*0x800,D)~=255; hopBlock(); move(want); press('A',2,used and 45 or 200); if used then press('Up',2,20); press('A',2,200) end; fa(60) end
-- same but stop just before the final A on Yes
function savestop(want) hopBlock(); move(want); press('A',2,45); press('Up',2,20) end
function resetNow(n,fr) if (fr or 2)>1 then hold('A',(fr or 2)-1) end; joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
function boottitle() for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150) end
function loadslot(want,tag) boottitle(); if tag then shot(tag) end; move(want); for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180) end
function difflist(o,n,a,b) local d={}; local sm=0; for j=a+1,b+1 do local x,y=o:byte(j),n:byte(j); if x~=y then sm=sm+y-x; d[#d+1]=string.format('%X:%02X>%02X',j-1,x,y) end end return #d..' bytes, sum '..sm..' | '..table.concat(d,' ') end
-- walk from standing after an inn load to beside the inn block again, for a save there
function onlyWalk() goto_(176,661,60); fa(10) end
function innSave(i) goto_(176,661,90); fa(20); save(i) end
function padSave(i) toBlock(); save(i) end
function closeMenu() for i=1,6 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60) end
function save(want) local used=memory.read_u8((want-1)*0x800,D)~=255; hopBlock(); move(want); press('A',2,used and 45 or 200); if used then press('Up',2,20); press('A',2,200) end; closeMenu() end
function rs(n,fr) savestate.load(IO..'Y.State'); resetNow(n,fr) end
-- what the card holds right after a reset, before any boot code runs
function what() local s=sl(1); if s==OLD then return 'old' elseif s==NEW then return 'new' end; return (good(1) and 'HIT ' or 'bad ') end
-- number of new bytes at the front (range, since equal bytes hide the exact place)
function cut() return cutof(sl(1)) end
function toInnBlock() toInn(); fa(60); innBlock() end
-- sell the 3 items from list place p on (0 = first), shop talk included, then leave the shop screen
function sell3(p,tag) openShop(); press('B',2,50); press('Down',2,20); press('A',2,60); for i=1,p do press('Down',2,14) end; if tag then shot(tag) end; for i=1,3 do press('A',2,40) end; if tag then shot(tag..'b') end; press('B',2,50); press('B',2,120) end
-- one whole lap by the recipe. n = reset instruction. Uses buttons and the reset only
function oneLap(n,tag) innSave(1); innSave(3); P('  start of lap',card()); goto_(176,661,60); lap(); info('  at the pad'); padSave(2); toBlock(); local o=sl(1); savestop(1); resetNow(n); P('  reset at',n,'slot 1',good(1) and 'sum ok' or 'SUM BAD','max FP on card',memory.read_u8(0xB2,D),'place',string.format('%02X',memory.read_u8(0x4CF,D))); loadslot(1,tag); info('  loaded slot 1') end
function sellJar(p) innToShop(); path{{505,194},{470,182}}; openShop(); press('B',2,50); press('Down',2,20); press('A',2,60); for i=1,p do press('Down',2,14) end; press('A',2,40); press('B',2,50); press('B',2,120); toInnBlock() end
-- N laps in a row on one card from power-on: no save states, no memory writes. NS = reset instruction per lap
function chainRun(NS) local f0=emu.framecount(); P('card at power-on:',card()); loadslot(1); info('start'); sellJar(4); info('Flower Jar sold, back at the inn')
 for i,n in ipairs(NS) do P('LAP',i,'frame',emu.framecount()-f0); oneLap(n,(#NS==i or i==1) and ('lap'..i) or nil) end; P('done, frames',emu.framecount()-f0) end
