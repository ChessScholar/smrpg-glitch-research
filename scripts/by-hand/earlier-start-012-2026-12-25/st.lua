-- the written setup from the two plain presets (slot 1 = 016, slot 2 = 012), buttons only
load(rd(R_..'e2e.lua'))(); math.randomseed(SEED)
local R=function(a,b) return math.random(a,b) end
function inv2() local g,i='','' for k=0,29 do local x=w8(0x1F864+k); if x~=255 then g=g..string.format('%02X ',x) end; x=w8(0x1F882+k); if x~=255 then i=i..string.format('%02X ',x) end end return coins()..' coins | gear '..g..'| items '..i end
function cornerIn() if room()~=337 then return nil end; hold('Up',R(7,16)); fa(R(2,15)); for _,k in ipairs{'Left','Up','Left','Up'} do hold(k,R(75,120)); fa(R(0,12)) end; return pos()=='32,104,0' end
function trade() hold('Down',70); fa(120); path{{440,692},{395,668},{398,625},{385,604},{345,600},{322,612},{295,618},{262,600},{246,578,40}}; hold('Up',40); fa(150); goto_(408,133,120); press('Up',3,10); for i=1,12 do if mode()==0xC3 then break end; press('A',2,75) end; fa(60); P(' shop',inv2()); shot('t0')
 press('A',2,50); for i=1,4 do press('Down',2,14) end; shot('t1'); press('A',2,50); P(' bought',inv2()); press('B',2,50); press('Down',2,20); press('A',2,60); shot('t2'); press('A',2,50); P(' sold item',inv2()); press('B',2,50); press('Down',2,20); press('A',2,60); for i=1,3 do press('Down',2,14) end; shot('t3'); press('A',2,50); P(' sold gear',inv2())
 for i=1,4 do if mode()==0xC0 then break end; press('B',2,60) end; fa(60); goto_(368,136,120); hold('Down',60); fa(150); path{{262,600},{295,618},{322,614},{352,602},{385,604},{398,625},{395,668},{440,692},{470,680}}; hold('Up',50); fa(150) end
