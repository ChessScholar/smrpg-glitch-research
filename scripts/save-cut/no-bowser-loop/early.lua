function boot1(img) if img then putsram(R_..'img\\'..img) end; joypad.set({Power=true}); emu.frameadvance(); tofield(K1b) end
function xy() return memory.read_u16_le(0x2000,D)/16,memory.read_u16_le(0x2002,D)/16,memory.read_u16_le(0x2004,D)/16 end
function goto_(tx,ty,maxf,stopr) local r0=room(); for i=1,maxf or 300 do local x,y=xy(); local k=''; if x<tx-1 then k='Right' elseif x>tx+1 then k='Left' end; if y<ty-1 then k=k..' Down' elseif y>ty+1 then k=k..' Up' end; if k=='' then return true end; hold(k,1); if room()~=r0 then return 'room' end end return false end
function inv() return 'items '..hex(0x1F882,16)..' coins '..coins()..' FP '..w8(0x1F8B1)..'/'..w8(0x1F8B2)..' frog '..w8(0x1F8B3) end
function sum0() local s=0 for i=0,0xCE do s=s+w8(0x1F800+i) end return s end
function path(L) for _,t in ipairs(L) do local r=goto_(t[1],t[2],t[3] or 110); if r=='room' then fa(150); return room() end end return false end
function innToShop() path{{96,700},{84,730},{80,760}}; hold('Down',90); path{{470,885},{560,925},{596,900},{612,884}} end
function flower() path{{500,190},{543,178},{590,160},{630,165},{672,192}}; path{{560,340,60},{500,350,80},{480,337,40}}; hold('B',20); fa(60); hold('B',20); fa(90); for i=1,6 do press('A',2,50) end end
function leaveBasement() path{{500,350,60},{552,330,90},{544,314,60},{520,304,60}} end
function trade() -- buy 1 Pick Me Up and 2 Mushrooms, sell 3 Mushrooms (shop list open)
 press('Down',2,14); press('Down',2,14); press('A',2,40); press('Up',2,14); press('Up',2,14); press('A',2,40); press('A',2,40); press('B',2,50); press('Down',2,20); press('A',2,60); for i=1,3 do press('A',2,40) end; press('B',2,50); press('B',2,120) end
function shopTrip() path{{630,165},{592,158},{560,166},{530,184},{505,194},{470,182}}; goto_(462,164,60); press('Up',3,10); for i=1,4 do press('A',2,75) end; trade() end
function toPad() path{{450,176,50},{432,188,60}}; path{{620,920,90},{660,945},{690,965},{704,1000}}; fa(120); press('Up',4,90); press('Left',4,120); press('A',2,300) end
function toBlock() goto_(190,300,160); goto_(160,288,60); fa(10) end
function hopBlock() hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(200) end
function lap() innToShop(); flower(); leaveBasement(); shopTrip(); toPad() end
function power() joypad.set({Power=true}); emu.frameadvance() end
-- edges of the passing range, coarse then exact
function edges(st,a,b,step) local lo,hi; for n=a,b,step do resetat(st,2,n); if sumok() and sram(0,0x7FE)~=OLD then lo=lo or n; hi=n end end; if not lo then return end
 for n=lo-step,lo do resetat(st,2,n); if sumok() and sram(0,0x7FE)~=OLD then lo=n break end end; for n=hi+step,hi,-1 do resetat(st,2,n); if sumok() and sram(0,0x7FE)~=NEW then hi=n break end end; return lo,hi end
-- reset at instruction n of frame 2, title, load slot 1, then hit the flower again, trade, save to slot 3, power on and load slot 3
function finishLap(n,tag) resetat('yes3.State',2,n); local s=sram(0,0x7FE); local c=cutof(s); for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if K0 then press(K0,3,60) end; if tag then shot(tag..'1') end
 for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180); P('reset',n,'cut',c,'|',st(),inv()); if tag then press('X',3,100); shot(tag..'2'); press('B',3,100) end end
function again(tag) lap(); if tag then shot(tag..'3') end; toBlock(); hopBlock(); if K3 then press(K3,3,30) else press('Down',3,30) end; press('A',2,200); P('slot 3 first byte',memory.read_u8(0x1000,D),'max FP',memory.read_u8(0x10B2,D)); power(); tofield(); P('after power-on:',st(),inv()) end
-- whole run from power-on, buttons + one timed reset, no save states. w = extra wait before the last jump
function full(n,w,tag) boot1('001only.bin'); P('RUN reset at',n,'extra wait',w,'| start',inv()); lap(); toBlock(); hopBlock(); press(KR or 'Right',3,30); press('A',2,200)
 power(); tofield(); toBlock(); fa(w); OLD=sram(0,0x7FE); hopBlock(); press(KL or 'Left',3,30); press('A',2,45); press('Up',2,20); hold('A',1)
 joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''})
 for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if tag then shot(tag..'1') end
 for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180); P(' after reset: slot 1 =',st(),inv()); lap(); toBlock(); hopBlock(); for i=1,(K3n or 1) do press('Down',3,30) end; press('A',2,200); power(); tofield(); P(' saved to slot 3, power-on:',st(),inv()) end
function kind() local s=sram(0,0x7FE); if s==OLD then return 'old file untouched' elseif s==NEW then return 'whole new file' elseif sumok() then return 'HIT' else return 'empty' end end
function map(st) savestate.load(IO..st); OLD=sram(0,0x7FE); NEW=fullsave(st); local last; for _,f in ipairs{1,2,3,4,6,10} do for n=0,(f==2 and 14000 or 9000),(f==2 and 250 or 4500) do resetat(st,f,n); local k=kind(); if k~=last then P('frame',f,'instr',n,k); last=k end end end end
function toInn() path{{450,176,50},{432,188,60}}; path{{560,925},{470,885},{440,865},{450,830},{470,800},{496,776}}; end
function toInn() path{{450,176,50},{432,188,60}}; path{{596,900},{560,925},{470,885},{436,864},{440,820},{446,800},{464,788},{496,774},{500,768}} end
function innBlock() path{{100,690},{176,664,160}}; hold('Right',1); goto_(176,664,40); fa(10) end
function innBlock() path{{76,715,60},{96,690,60},{120,672,60},{176,662,90}}; fa(10) end
function innBlock() path{{76,715,60},{96,700,60},{137,700,60},{176,661,90}}; fa(10) end
function toBox() path{{500,190},{543,178},{590,160},{630,165},{672,192}}; path{{560,340,60},{500,350,80},{480,337,40}} end
function hits(k) for i=1,k do hold('B',20); fa(90); for j=1,5 do press('A',2,50) end end end
function shopTalk() path{{630,165},{592,158},{560,166},{530,184},{505,194},{470,182}}; goto_(462,164,60); press('Up',3,10); for i=1,4 do press('A',2,75) end end
function difft(o,n) local d={}; local sm=0; for j=1,0x6DC do local x,y=o:byte(j),n:byte(j); if x~=y then sm=sm+y-x; d[#d+1]=string.format('%X:%02X>%02X(%d)',j-1,x,y,sm) end end return table.concat(d,' ') end
function openShop() goto_(462,164,60); press('Up',3,10); for i=1,12 do if mode()==0xC3 then break end; press('A',2,75) end; fa(40) end
function shopTrip() path{{630,165},{592,158},{560,166},{530,184},{505,194},{470,182}}; openShop(); trade() end
function openShop() goto_(462,164,60); press('Up',3,10); for i=1,12 do if mode()==0xC3 then break end; press('A',2,75) end; fa(60); press('A',2,50) end
