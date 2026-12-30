CARD='001_untouched.srm'; ROWS={3,4,5}; W=34; N=9060; TAG='m1'; SAVEST=true
-- one run from power-on: no save states, no memory writes. CARD, ROWS, W, N, TAG set before this file
local img=rd(R_..'img\\'..CARD):sub(1,0x2000); P('RUN',TAG,'wait',W,'reset at',N,'| card untouched at start:',sram(0,0x2000)==img)
power(); tofield(); P('loaded slot 1:',st(),inv()); goto_(176,661,90); fa(20); buyTrip(ROWS); saveSlot(1,true); P('saved to slot 1, sum ok',sumokS(1),'| slot 2 never used:',slotbytes(2)==string.rep(string.char(255),0x7FE))
local s1=sram(0,0x7FC); power(); tofield(); fa(W); hopBlock(); press('Right',3,30); shot(TAG..'_1')
hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=N}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''})
P('after reset: 3D4',string.format('%02X',memory.read_u8(0x800+0x3D4,D)),'slot 2 sum ok',sumokS(2),'slot 1 unchanged',sram(0,0x7FC)==s1); wr(IO..TAG..'_card.bin',sram(0,0x2000))
for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); shot(TAG..'_2'); P('file select: cursor on slot',memory.read_u8(0x7FE,D)+1,'slot 2 byte 0',string.format('%02X',memory.read_u8(0x800,D)))
if memory.read_u8(0x7FE,D)~=1 then press('Right',3,40) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180); P('loaded slot 2:',st(),inv()); shot(TAG..'_3')
if SAVEST then savestate.save(IO..TAG..'_loaded.State') end
press('X',3,100); local l={}; for i=0,8 do l[#l+1]=w8(0x91C+i) end; P('menu list',table.concat(l,',')); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end
if w8(0x91C+w8(0x928))~=7 then P('NO SWAP') return end
press('A',3,110); shot(TAG..'_4'); local function bag() local t={} for i=0,0xB4 do t[#t+1]=w8(0x1F800+i) end return t end; local a=bag()
press('A',2,20); press('Right',2,12); for i=1,(DOWN or 173) do press('Down',2,8) end; P('cursor col,row',w8(0x929),w8(0x92A)); press('A',2,60); shot(TAG..'_5'); for i=1,3 do press('B',2,90) end; fa(120)
local z=bag(); local d={}; for i=1,#a do if a[i]~=z[i] then d[#d+1]=string.format('%X:%02X',i-1,z[i]) end end; P('after the trade:',st(),'changed',#d,table.concat(d,' ')); shot(TAG..'_6')
