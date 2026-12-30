CARD='001_untouched.srm'; ROWS={3,4,5}; W=16; N=9067; TAG='f3'
-- one run from power-on to Smithy's Factory: no save states, no memory writes. CARD, ROWS, W, N, TAG set before this file
local img=rd(R_..'img\\'..CARD):sub(1,0x2000); P('RUN',TAG,'wait',W,'reset at',N,'| card untouched at start:',sram(0,0x2000)==img)
power(); tofield(); goto_(176,661,90); fa(20); buyTrip(ROWS); saveSlot(1,true); P('saved to slot 1, sum ok',sumokS(1),'| slot 2 never used:',slotbytes(2)==string.rep(string.char(255),0x7FE))
power(); tofield(); fa(W); hopBlock(); press('Right',3,30)
hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=N}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''})
P('after reset: slot 2 sum ok',sumokS(2))
for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150)
if memory.read_u8(0x7FE,D)~=1 then press('Right',3,40) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180); P('loaded slot 2:',st(),'Mario lv',w8(0x1F800))
innToMap(); P('map',mode()==0xC3,'spot',spot()); local t={}; for d in ('U L U A U U'):gmatch('%S') do t[#t+1]=d..'>'..mv(({U='Up',L='Left',A='A'})[d]) end; P(table.concat(t,' ')); press('A',3,500); P('entered',st()); shot(TAG..'_1')
for i=1,40 do hold('Up Right',10) end; P('after walking',st(),'Mario lv',w8(0x1F800)); shot(TAG..'_2')
