-- from power-on, buttons and one timed Reset, no save states, no writes after the card is in
load(rd(R_..'swap2.lua'))(); load(rd(R_..'rt.lua'))(); load(rd(R_..'hopk.lua'))()
putsram(R_..'img/on0.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/on0.bin'); title(); if TAG=='1' then shot('fs_before') end
if cursor()~=2 then nav(cursor(),2) end; local h=hopk(K); nav(2,1); press('A',2,45); if TAG=='1' then shot('question') end; press('Up',2,20); local old=memory.read_u8(0x3D4,D); rawreset(2,N); title(); shot('fs_after'..TAG)
P('run',TAG,'heights old/new',string.format('%02X/%02X',old,h),'reset',N,'| slot 1: LV',memory.read_u8(0,D),'stars',memory.read_u8(0x4C5,D))
if memory.read_u8(0,D)~=255 then if cursor()~=1 then nav(cursor(),1) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(200); P(' loaded',st()); hold('Right',25); fa(30); P(' walked to',pos())
press('X',3,100); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end; P(' Swap line',w8(0x91C+w8(0x928))==7); press('A',3,110); shot('swap'..TAG); P(' members on the swap screen',w8(0x925)) end
