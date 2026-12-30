R_=[[C:\SMRPG\smrpg-hunt-ffslot\]]
D='CARTRAM'
function fa(n) for i=1,(n or 1) do emu.frameadvance() end end
function hold(k,n) local t={}; for w in k:gmatch('%S+') do t['P1 '..w]=true end for i=1,n do joypad.set(t); emu.frameadvance() end end
function press(k,h,w) hold(k,h or 2); fa(w or 20) end
function sram(a,n) local t={}; for i=0,n-1 do t[#t+1]=string.char(memory.read_u8(a+i,D)) end return table.concat(t) end
function putsram(p) local s=rd(p); for i=1,#s do memory.write_u8(i-1,s:byte(i),D) end end
function ir(a) return memory.read_u8(a,'SA1 IRAM') end
function room() return ir(0x30)+256*ir(0x31) end
function party() local n=ir(0x32); local s='n'..n..':' for i=0,4 do s=s..ir(0x33+i)..',' end return s end
function pos() local o={} for i=0,4,2 do o[#o+1]=math.floor(memory.read_u16_le(0x2000+i,D)/16) end return table.concat(o,',') end
function flag(a,b) return (math.floor(memory.read_u8(0x3000+a-0x7000,D)/2^b))%2 end
function coins() return memory.read_u16_le(0x1F8AF,'WRAM') end
function mode() return memory.read_u8(0xB,'WRAM') end
function st() return 'room '..room()..' '..party()..' pos '..pos()..' mode '..string.format('%02X',mode())..' 7062.2='..flag(0x7062,2)..' coins '..coins()..' f'..emu.framecount() end
function shot(n) client.screenshot(IO..n..'.png') end
function setbytes(o,n) OLD=o; NEW=n end
-- where does the new part end? returns lo,hi (cut can be anywhere in lo..hi because equal bytes hide it) or BAD
function cutof(s) local lo,hi=0,0x7FE; local bad
  for j=1,0x7FE do local a,o,n=s:byte(j),OLD:byte(j),NEW:byte(j); if o~=n then if a==n then if hi<0x7FE then bad=bad or j-1 end lo=j elseif a==o then if hi==0x7FE then hi=j-1 end else bad=bad or j-1 end end end
  if bad then return string.format('BAD@%X',bad) end return string.format('%X-%X',lo,hi) end
-- run frames up to fr-1 with A held, then reset after n instructions of frame fr
function resetat(state,fr,n) savestate.load(IO..state); if fr>1 then hold('A',fr-1) end
  joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
-- shared bits copied from the Reset test, checked against slot SLOT (1-4) instead of slot 1
function w8(a) return memory.read_u8(a,'WRAM') end
function slotbytes(s) return sram((s-1)*0x800,0x7FE) end
function sumokS(s) local o=(s-1)*0x800; local t=0 for i=0,0x7FB do t=t+memory.read_u8(o+i,D) end return (0xFFFF-t%65536)==memory.read_u16_le(o+0x7FC,D) end
function tofield() for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180) end
function power() joypad.set({Power=true}); emu.frameadvance() end
function dumpslots(t) for s=0,3 do local c={}; for i=0,0x7FF do local v=memory.read_u8(s*0x800+i,D); c[v]=(c[v] or 0)+1 end local m,k=0,0; for v,n in pairs(c) do if n>k then m,k=v,n end end P(t,'slot',s+1,'most common',string.format('%02X x%d',m,k),'byte0',string.format('%02X',memory.read_u8(s*0x800,D)),'452',string.format('%02X',memory.read_u8(s*0x800+0x452,D))) end end
function hopBlock() hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(250) end
-- first byte of slot s that is not the new file; everything from there on must be FF
function cutS(s,new) local t=slotbytes(s); local j=1; while j<=0x7FE and t:byte(j)==new:byte(j) do j=j+1 end
  for k=j,0x7FE do if t:byte(k)~=0xFF then return string.format('mixed@%X',k-1) end end return string.format('%X',j-1) end
function xy() return memory.read_u16_le(0x2000,D)/16,memory.read_u16_le(0x2002,D)/16,memory.read_u16_le(0x2004,D)/16 end
function goto_(tx,ty,maxf,stopr) local r0=room(); for i=1,maxf or 300 do local x,y=xy(); local k=''; if x<tx-1 then k='Right' elseif x>tx+1 then k='Left' end; if y<ty-1 then k=k..' Down' elseif y>ty+1 then k=k..' Up' end; if k=='' then return true end; hold(k,1); if room()~=r0 then return 'room' end end return false end
function inv() return 'items '..hex(0x1F882,16)..' coins '..coins()..' FP '..w8(0x1F8B1)..'/'..w8(0x1F8B2)..' frog '..w8(0x1F8B3) end
function path(L) for _,t in ipairs(L) do local r=goto_(t[1],t[2],t[3] or 110); if r=='room' then fa(150); return room() end end return false end
function innToShop() path{{96,700},{84,730},{80,760}}; hold('Down',90); path{{470,885},{560,925},{596,900},{612,884}} end
function toInn() path{{450,176,50},{432,188,60}}; path{{596,900},{560,925},{470,885},{436,864},{440,820},{446,800},{464,788},{496,774},{500,768}} end
function openShop() goto_(462,164,60); press('Up',3,10); for i=1,12 do if mode()==0xC3 then break end; press('A',2,75) end; fa(60); press('A',2,50) end
function innBlock() path{{76,715,60},{96,700,60},{137,700,60},{176,661,90}}; fa(10) end
function closeMenu() for i=1,6 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60) end
-- buy list: rows of the shop list (0 = top), bought in rising order
function buyTrip(rows,tag) innToShop(); path{{505,194},{470,182}}; P('  in shop',st()); openShop(); if tag then shot(tag..'s1') end; local c=0; for _,r in ipairs(rows) do for i=1,r-c do press('Down',2,14) end; c=r; press('A',2,50) end; if tag then shot(tag..'s2') end; press('B',2,50); press('B',2,120); closeMenu(); P('  bought',inv(),st()); toInn(); fa(60); innBlock(); goto_(176,661,90); fa(20); P('  back',st()) end
function saveSlot(s,over) hopBlock(); if s==2 then press('Right',3,30) end; press('A',2,over and 45 or 200); if over then press('Up',2,20); press('A',2,200) end; closeMenu() end
function collect(state,file,n) local f=io.open(IO..file,'wb'); for w=0,n-1 do savestate.load(IO..state); fa(w); hopBlock(); press('Right',3,30); hold('A',2); fa(60); f:write(string.char(w)..slotbytes(2)) end f:close() end
function hex(a,n) local s='' for i=0,n-1 do s=s..string.format('%02X ',w8(a+i)) end return s end
