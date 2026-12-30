-- Moleville 015 over 012, buttons only. MB='Left' (slot 2 to 1) on JP, 'Up' on US. MD = presses slot 1 to 4
function moleTrade() hold('Down',70); fa(120)
 path{{440,692},{395,668},{398,625},{385,604},{345,600},{322,612},{295,618},{262,600},{246,578,40}}; hold('Up',40); fa(150); goto_(408,133,120); press('Up',3,10); for i=1,12 do if mode()==0xC3 then break end; press('A',2,75) end; fa(60)
 press('A',2,50); for i=1,8 do press('Down',2,14) end; press('A',2,50); press('B',2,50); press('Down',2,20); press('Down',2,20); press('A',2,60); for i=1,3 do press('Down',2,14) end; press('A',2,50)
 for i=1,4 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60); goto_(368,136,120); hold('Down',60); fa(150)
 path{{262,600},{295,618},{322,614},{352,602},{385,604},{398,625},{395,668},{440,692},{470,680}}; hold('Up',50); fa(150); goto_(60,122,80); goto_(48,117,60); fa(10) end
function moleSlot(s) return memory.read_u8(s*0x800,D),memory.read_u8(s*0x800+0x4C5,D) end
function moleReset(n) hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}); for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150) end
function mole(n,w,tag) boot1('015_012.bin'); P('RUN reset at',n,'extra wait',w,'| start',inv()); local s0=sum0(); moleTrade(); P(' trade: sum change',sum0()-s0,inv()); hopBlock(); press('A',2,200); power(); tofield(); fa(w); OLD=sram(0,0x7FE); hopBlock(); press(MB or 'Left',3,30); press('A',2,45); press('Up',2,20)
 savestate.save(IO..'my.State'); NEW=fullsave('my.State'); savestate.load(IO..'my.State'); moleReset(n); local s=sram(0,0x7FE); P(' slot 1 after reset: checksum ok',sumok(),'level byte',s:byte(1),'star byte',s:byte(0x4C6)); if tag then shot(tag..'1') end
 for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180); P(' loaded:',st(),inv(),'Mario lv',w8(0x1F800),'Geno lv',w8(0x1F83C),'Mallow lv',w8(0x1F850)); if tag then press('X',2,90); shot(tag..'2'); press('B',2,90) end
 hopBlock(); for i=1,#(MD or {'Right','Down'}) do press((MD or {'Right','Down'})[i],3,30) end; press('A',2,200); if tag then shot(tag..'3') end; power(); tofield(); P(' saved to slot 4, power-on:',st(),inv(),'Mario lv',w8(0x1F800)) end
