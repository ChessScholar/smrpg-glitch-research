-- same steps as the corner routine, but B goes on a music beat. land = frame Mario lands; the beat is 72 frames later (6th beat of the inn tune, 30 frames a beat, first note 78 frames before the landing)
load(rd(R_..'swap2.lua'))(); load(rd(R_..'rt.lua'))(); load(rd(R_..'e2e.lua'))()
BIAS=BIAS or 0
function beathop(sdj) hold('A',2); local seen,land=false,nil; local n=0; local target
 while n<460 do n=n+1; local z=memory.read_u16_le(0x2004,D); local inroom=room()==337 and mode()==0xC0; if inroom and z>0 then seen=true end; if inroom and seen and z==0 and not land then land=n; target=land+72+math.floor(BIAS+gauss()*sdj+0.5) end
  local b=target and n>=target and n<target+6; hold(b and 'Up B' or 'Up',1); if land and mode()==0xC3 then break end end
 fa(150); return mode()==0xC3 and memory.read_u8(0x2004,D) or -1, target and target-land or -1 end
function blj(s,sd) pick(s); LS=s; return beathop(sd) end
function pw(card) putsram(R_..'img/'..card); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/'..card); title() end
function dump(name) local g=io.open(R_..'img/'..name,'wb'); g:write(sram(0,0x8000)); g:close() end
