-- FORCED: which unmarked slots break the last part, and where it first leaves the route
if not LL then LL={}; for l in io.lines(R_..'long.inp') do LL[#LL+1]=l end end
local function line(l) local t={}; local n=tonumber(l:sub(2,6)); if l:sub(8,8)=='r' then t.Reset=true; joypad.setanalog({['Reset Instruction']=n}) end; local b=l:sub(11,22); for i=1,12 do if b:sub(i,i)~='.' then t['P1 '..ORDER[i]]=true end end; joypad.set(t); FA(); if t.Reset then joypad.setanalog({['Reset Instruction']=''}) end end
local CKF={177037,177100,177234,183287,183292,183330,183400,183600,184238,184300}; local REF={}
for _,c in ipairs{{'marked all',{}},{'unmarked 3,4',{[2]=1,[3]=1}},{'unmarked 1,2',{[0]=1,[1]=1}}} do savestate.load(IO..'e0.State'); for i=0,0x1FFF do memory.write_u8(i,0,D) end; for s=0,3 do if not c[2][s] then memory.write_u8(s*0x800,255,D) end end
 local s=''; for n=176522,184300 do line(LL[n]); for _,k in ipairs(CKF) do if k==n then local h=st(); if c[1]=='marked all' then REF[k]=h end; s=s..' '..k..(h==REF[k] and ':same' or ':DIFF['..h..']') end end end
 P(c[1],s,'| first bytes now',string.format('%02X %02X %02X %02X',memory.read_u8(0,D),memory.read_u8(0x800,D),memory.read_u8(0x1000,D),memory.read_u8(0x1800,D))) end
