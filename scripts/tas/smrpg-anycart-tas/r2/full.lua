-- full.lua: both warps in one go from power-on, no save states, no memory writes after the card is put in. W = frames waited on the first screen, N1/N2 = Reset instructions
local function A_() for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180) end
local function shopkeeper() goto_(462,164,60); press('Up',3,10); for i=1,30 do if mode()==0xC3 then break end; press('A',2,75); if i%8==0 then press('Up',3,10) end end; fa(60) end
local function toMap() -- 03E -> 14D -> world map
 hold('Down',4); goto_(186,722,100); fa(10); hold('Left B',14); hold('Left',10); fa(20); hold('Down',12); fa(260); hold('Down',8); fa(20); hold('Down Left',90); fa(200) end
local function toShop() mv('Up'); press('A',3,300); press('A',3,300); path{{640,955},{590,925},{590,903}}; push('Up',30); if room()==0x17 then push('Up Right',40) end; if room()==0x17 then push('Up Left',40) end; path{{505,194},{470,182}} end
local function leaveShop() for i=1,8 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60); goto_(471,183,90); goto_(440,176,60); push('Down Left',60)
 for try=1,10 do path{{590,922,90}}; for i=1,220 do local x,y=xy(); hold(((x-590)*0.5+922>y+2) and 'Down' or 'Down Right',1); if mode()~=0xC0 then break end end; fa(try==1 and 200 or 230); if mode()==0xC3 then break end end end
local function list(ks) for _,k in ipairs(ks) do if k=='A' then press('A',2,40) else press(k,2,20) end end end
local function s1(n) local s=sl(1); return string.format('slot 1 room bytes %02X %02X sum %s',s:byte(0x3C1),s:byte(0x3C2),good(1) and 'ok' or 'BAD') end
local function find(st) savestate.save(IO..st..'.State'); local old=sl(1); press('A',2,200); setbytes(old,sl(1)); local lo,hi=9700,10500; while hi-lo>1 do local m=(lo+hi)//2; savestate.load(IO..st..'.State'); resetNow(m); local L=tonumber((cutof(sl(1))):match('^(%x+)') or 'FFF',16); if L>=0x3C1 then hi=m else lo=m end end; savestate.load(IO..st..'.State'); resetNow(hi); P('found n',hi,cutof(sl(1)),good(1)); savestate.load(IO..st..'.State'); return hi end
function fullrun(W,N1,N2,tag)
 power(); fa(W); loadslot(2); P('start',where_(),inv())
 toMap(); toShop(); shopkeeper(); if room()~=0x2F then P('no shop',where_()) return end
 if mode()~=0xC3 then shopkeeper() end
 press('Down',2,30); press('A',2,60); list{'A','A','Down','A'}; press('B',2,50); press('Up',2,30); press('A',2,50); list{'Down','Down','Down','A','A'}; P('trade 1',inv()); press('B',2,50); press('B',2,120); leaveShop(); P(where_())
 press('Right',6,150); press('A',3,300); press('A',3,300); goto_(120,180,100); goto_(150,170,60); hold('Up Right B',16); hold('Up Right',8); fa(20); hold('Down',12); fa(260); hold('Down Right',14); fa(20); goto_(208,722,60); goto_(208,714,60); fa(10); P(where_())
 hopBlock(); move(2); press('A',2,45); press('Up',2,20); press('A',2,200); for i=1,6 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60); goto_(208,714,60); fa(10); hopBlock(); move(1); press('A',2,45); press('Up',2,20)
 if not N1 then N1=find(tag..'_x1') end
 resetNow(N1); P('Reset 1',s1()); boottitle(); move(1); A_(); P(where_()); shot(tag..'1'); if room()~=0x13E then return end
 goto_(160,655,60); hold('Down Left',30); fa(200); path{{420,140},{350,170},{280,190},{220,180},{180,170},{176,156}}; fa(10); hopBlock(); move(1); press('A',2,60); press('Up',2,20); press('A',2,200); for i=1,6 do if mode()==0xC0 then break end; press('B',2,60) end; P('saved in',where_(),s1())
 fa(60); joypad.set({Reset=true}); emu.frameadvance(); loadslot(2); toMap(); toShop(); shopkeeper(); press('Down',2,30); press('A',2,60); list{'Down','A','Down','A','A'}; press('B',2,50); press('Up',2,30); press('A',2,50); list{'Down','Down','Down','Down','Down','Down','A','A'}; P('trade 2',inv()); press('B',2,50); press('B',2,120); leaveShop(); P(where_())
 mv('Up'); mv('Left'); press('A',3,300); path{{250,350},{215,320},{190,300},{160,294},{160,291}}; P(where_()); fa(10); hopBlock(); move(1); press('A',2,45); press('Up',2,20)
 if not N2 then N2=find(tag..'_x2') end; FN={N1,N2}
 resetNow(N2); P('Reset 2',s1()); boottitle(); move(1); A_(); P(where_(),inv()); shot(tag..'2') return room()==0x110 end
function putcard() power(); fa(5); for i=0,0x1FFF do memory.write_u8(i,255,D) end; local s=rd(R_..'r2\\card1.bin'); for i=1,#s do memory.write_u8(i-1,s:byte(i),D) end end
