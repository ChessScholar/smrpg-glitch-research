-- the Mario's Pad steps with buttons and Resets only, from the two Moleville saves. positions are only read the way a person would look at the screen
load(rd(R_..'e2e.lua'))(); load(rd(R_..'rtp.lua'))()
local BZ=0x22A4
function px() return math.floor(memory.read_u16_le(0x2000,D)/16) end
function py() return math.floor(memory.read_u16_le(0x2002,D)/16) end
function spot() return mainmemory.read_u8(0x9E5) end
function eyesB(sd) local n=0; while memory.read_u16_le(BZ,D)~=187 and n<200 do hold('Up',1); n=n+1 end; while memory.read_u16_le(BZ,D)>=186 and n<260 do hold('Up',1); n=n+1 end; local w=math.max(0,math.floor(3+gauss()*sd+0.5)); if w>0 then hold('Up',w) end; hold('Up B',R2(3,10)); for i=1,110 do hold('Up',1); if mode()==0xC3 then break end end; fa(170); return mode()==0xC3 end
function R2(a,b) return math.random(a,b) end
function travel() for i=1,120 do hold('Down',1); if room()~=337 then break end end; fa(R2(130,170)); hold('Down',R2(110,150)); for i=1,200 do hold('Left',1); if mode()==0xC3 then break end end; fa(R2(280,330)); local t=string.format('%02X',spot())
 for _,k in ipairs{'Right','A','Right','Right','Up','Right','Up','Up','A','Up','Left','A'} do hold(k,k=='A' and 3 or R2(4,8)); fa(k=='A' and R2(320,350) or R2(170,190)); t=t..string.format(' %02X',spot()) end; return room()==16,t end
function walk(tx,ty) for k=1,260 do local x,y=px(),py(); local d=(x>tx+1 and 'Left ' or x<tx-1 and 'Right ' or '')..(y>ty+1 and 'Up' or y<ty-1 and 'Down' or ''); if d=='' then break end; hold((d:gsub(' $','')),1) end end
function padwalk() local ty=293+R2(-10,10); for i=1,150 do hold('Up',1); if py()<=ty then break end end; fa(R2(0,12)); XL=''   -- picture 2: get Mario to the left of the block, trees stop him
 for t=1,6 do for i=1,R2(170,200) do hold('Left',1) end; XL=XL..px()..','..py()..' '; if px()<=152 then break end; if py()<=284 then hold('Down',R2(6,14)) else hold('Up',R2(6,14)) end end; local tries=0
 for a=1,6 do tries=a; local tx,ty=160+R2(-9,9),R2(286,303); for k=1,110 do local x,y=px(),py(); local d=(x>tx+1 and 'Left ' or x<tx-1 and 'Right ' or '')..(y>ty+1 and 'Up' or y<ty-1 and 'Down' or ''); if d=='' then break end; hold((d:gsub(' $','')),1) end
  fa(R2(5,60)); hold('Up B',R2(3,10)); for i=1,70 do hold('Up',1); if mode()==0xC3 then break end end; fa(150); if mode()==0xC3 then return a end; fa(20) end; return nil end
function move(s) loadwait(s); local ok,t=travel(); if not ok then P('lost on the map',t,room()); return end; local a=padwalk(); if a then store(s) end; P('slot',s,'map',t,'| left of the block at',XL,'jumps needed',a,'| first save',cam(s)); plainreset() end
