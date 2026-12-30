-- KIND hit|full ; W wait ; N reset instr ; CARD ; SLOT2 'ff' or other (needs the overwrite question)
local ok,err=pcall(function()
 IO=R..'out\\'; local p,r,w_,s_=P,rd,wr,shot; dofile(R..'ffh.lua'); shot=function(n) s_(n) end
 local function swapmenu(n) press('X',3,100); local l={}; for i=0,8 do l[#l+1]=w8(0x91C+i) end; local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end
   local has=w8(0x91C+w8(0x928))==7; P(n,'menu list',table.concat(l,','),'Swap command',has); shot(n..'_menu'); if has then press('A',3,110); P(n,'swap screen: members',w8(0x925),'col,row',w8(0x929),w8(0x92A)); shot(n..'_swap') end; return has end
 local function pick2() for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); shot('files'); P('file select cursor on slot',memory.read_u8(0x7FE,D)+1,'slot 2 byte 0',string.format('%02X',memory.read_u8(0x800,D)),'swap byte',string.format('%02X',memory.read_u8(0x800+0x452,D)))
   if memory.read_u8(0x7FE,D)~=1 then press('Right',3,40) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180); P('loaded:',st(),inv()) end
 P('card as given',sram(0,0x2000)==rd(R..'bak\\'..CARD):sub(1,0x2000),KIND,'wait',W,'reset',N)
 power(); tofield(); P('slot 1:',st(),inv()); goto_(176,661,90); fa(20); buyTrip({3,4,5}); saveSlot(1,true); P('saved slot 1, sum ok',sumokS(1),'coins',coins())
 local s1=sram(0,0x7FC); local before2=slotbytes(2); power(); tofield(); fa(W); hopBlock(); press('Right',3,30)
 if ASK then press('A',2,45); press('Up',2,20) end; shot('ask')
 if KIND=='full' then press('A',2,200); P('finished save: slot 2 sum ok',sumokS(2),'swap byte',string.format('%02X',memory.read_u8(0x800+0x452,D))) else
 hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=N}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
 local a=slotbytes(2); local lo,hi=0,0; for j=1,0x7FE do if a:byte(j)~=before2:byte(j) then hi=j end end
 P('slot 2: last changed byte',string.format('%X',hi-1),'3D4',string.format('%02X',a:byte(0x3D5)),'sum ok',sumokS(2),'slot 1 unchanged',sram(0,0x7FC)==s1); wr(IO..TAG..'.srm',sram(0,0x8000))
 if KIND=='full' then power() end
 pick2(); if room()==0 or mode()~=0xC0 then P('slot 2 does not load') return end
 local has=swapmenu('a'); if not has then return end
 if DOWN~=0 then press('A',2,20); press('Right',2,12); end; for i=1,DOWN or 173 do press('Down',2,8) end; P('cursor',w8(0x929),w8(0x92A)); if DOWN~=0 then press('A',2,60) end; shot('a_traded'); for i=1,3 do press('B',2,90) end; fa(120); P('after trade',st())
 local bag=hex(0x1F800,0xB5); local tr=0; for k=0,7 do goto_(176,670+k,60); fa(10+7*k); goto_(176,661,90); fa(20); hopBlock(); tr=k+1; if mode()==0xC3 then break end end; P('hops needed',tr,'pos',pos()); shot('save2'); P('save menu open',string.format('%02X',mode())); press('A',2,45); press('Up',2,20); press('A',2,200); closeMenu()
 P('saved again: slot 2 sum ok',sumokS(2),'swap byte',string.format('%02X',memory.read_u8(0x800+0x452,D)),'slot 1 unchanged',sram(0,0x7FC)==s1); wr(IO..TAG..'_2.srm',sram(0,0x8000))
 power(); pick2(); P('bag and stats same after reload',hex(0x1F800,0xB5)==bag); swapmenu('b')
end); if not ok then P('ERR',err) end; P('END'); LOG:close(); client.exit()
