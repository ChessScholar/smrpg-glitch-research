load(rd(R_..'human.lua'))()
-- pick the file on file select, wait until the room has loaded, Up held, one B press on frame j, then hands off until the save menu is up
function pickj(state,j) if state then savestate.load(IO..state) end; hold('A',2); local n=0; while room()==0 or room()==POWROOM do fa(1); n=n+1; if n%76==0 then hold('A',2) end; if n>400 then return false end end
 hold('Up',j-1); hold('Up B',10); for i=1,120 do fa(1); if mode()==0xC3 then break end end; fa(160); return mode()==0xC3 end
-- save menu is up with the hand on slot a: save to slot b (says Yes if the slot is used)
function saveslot(a,b) nav(a,b); local used=first(b)~=255; press('A',2,45); if used and b~=a then press('Up',2,20); press('A',2,200) elseif used then press('Up',2,20); press('A',2,200) else fa(160) end end
function menu90() hopBlock(); fa(60); return mode()==0xC3 end
-- like a person: A on the file, then Up held and B tapped every per frames (each gap a bit random), let go once Mario has jumped. returns height once the save menu is up
function tapload(per,sd) hold('A',2); fa(20); local n,left,on=0,math.random(0,math.floor(per)),false; local jumped=0; local landed=false
 while n<700 do n=n+1; if left<=0 then on=not on; left=math.max(1,math.floor(per/2+gauss()*sd+0.5)) end; left=left-1
  if n%90==0 and room()==0 then hold('A',2) end
  local z=room()~=0 and memory.read_u16_le(0x2004,D)/16 or 0; if room()~=0 and mode()==0xC0 and n>100 and z<1 then landed=true end; if landed and z>4 and mode()==0xC0 then jumped=jumped+1 end
  if jumped>12 then fa(1) else hold(on and 'Up B' or 'Up',1) end
  if mode()==0xC3 and room()~=0 and jumped>0 then break end end
 fa(160); return mode()==0xC3 and memory.read_u8(0x2004,D) or -1, n end
-- like tapload, but Up stays held until the save menu fades in (what the written steps say)
function tapU(per,sd,rel) hold('A',2); fa(20); local n,left,on=0,math.random(0,math.floor(per)),false; local landed,j=false,0
 while n<700 do n=n+1; if left<=0 then on=not on; left=math.max(1,math.floor(per/2+gauss()*sd+0.5)) end; left=left-1; if n%90==0 and room()==0 then hold('A',2) end
  local z=room()~=0 and memory.read_u16_le(0x2004,D)/16 or 0; if room()~=0 and mode()==0xC0 and n>100 and z<1 then landed=true end; if landed and z>4 then j=j+1 end
  if j>(rel or 30) then fa(1) else hold((on and j<8) and 'Up B' or 'Up',1) end; if mode()==0xC3 and room()~=0 and j>0 then break end end
 fa(160); return mode()==0xC3 and memory.read_u8(0x2004,D) or -1,n end
