load(rd(R_..'swap2.lua'))(); load(rd(R_..'rt.lua'))()
function putcard(f) putsram(R_..f); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..f); title() end
function verdict() local ok,size,sw=good1(); local p=memory.read_u8(0x59C,D); if first(1)==255 then return 'erased' end; if not ok then return 'broken' end; if size==TG.old and p~=TG.done then return 'early' end; if size==TG.new and p==TG.undone then return 'HIT' end; if size==TG.new then return 'late' end; return 'other '..size..' '..string.format('%02X',p) end
function cutnow() local n=0; for a=0x3C2,0x7FD do if memory.read_u8(a,D)~=memory.read_u8(0x800+a,D) then return string.format('%X',a) end end return 'full' end
MID=10110
-- TG for 015 alone: slot 1 = after Bowser (4 members), new = before Bowser (3 members); hit = 3 members with Swap
function verdict015() local ok,size,sw=good1(); if first(1)==255 then return 'erased' end; if not ok then return 'broken' end; if size==4 then return 'early' end; return sw==1 and 'HIT' or 'late' end
F0=0; function fr() return emu.framecount() end
function lj(s,sd) nav(cursor(),s); LS=s; local h=humanhop('one',sd); return h end
function store(s) nav(LS,s); local used=first(s)~=255; press('A',2,45); if used then press('Up',2,20) end; if used then press('A',2,200) else fa(160) end end
-- one pair: put the old file back in slot 1 (from slot 3), then load slot 2, jump, open the question on slot 1
function pair(sd) local tries=0; repeat tries=tries+1; local h=lj(3,sd); if h>=0 then store(1) end; plainreset() until h>=0 or tries>5; local a=fr(); local h; tries=0; repeat tries=tries+1; h=lj(2,sd); if h<0 then plainreset() end until h>=0 or tries>5
 nav(2,1); fa(math.random(0,20)); press('A',2,45); press('Up',2,20); return memory.read_u8(0x3D4,D),h%256 end
