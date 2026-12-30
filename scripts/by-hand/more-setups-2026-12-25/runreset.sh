#!/bin/bash
# C: random human-like Resets (gap spread 10 ms, no aiming by script) on the prepared jumps, 50 s per part
cd /c/SMRPG/smrpg-hunt-setups/bz
for s in $(seq $1 $2); do cat > r_$s.lua <<L
load(rd(R_..'beat.lua'))(); math.randomseed(700+$s); local t0=os.time(); local C={}; local n=0
local S={}; for i=1,5 do for j=1,8 do local f=io.open(IO..'y'..i..'_'..j..'.State','rb'); if f then f:close(); S[#S+1]='y'..i..'_'..j end end end
while os.time()-t0<50 do local nm=S[math.random(#S)]; savestate.load(IO..nm..'.State'); local h=memory.read_u8(0x2004,D); local oh=memory.read_u8(0x3D4,D)
 local t=37.7+10*gauss()-16.64*math.random(); local f,k=when2(t); rawreset(f,k); fa(2); local ok,size,sw=good1()
 local r; if size==4 then r=ok and 'early' or 'broken-early' elseif ok and sw==1 then r='HIT' elseif ok then r='late' else r='empty' end
 C[r]=(C[r] or 0)+1; n=n+1; local g=io.open(R_..'tries.txt','a'); g:write(string.format('%d %s %s %02X %02X %.2f\n',$s,nm,r,oh,h,t)); g:close()
 if r=='HIT' then dump('hit_beat_$s'..'_'..n..'.bin') end end
local x=''; for k,v in pairs(C) do x=x..k..' '..v..' ' end; P('part $s states',#S,'tries',n,x)
L
bash run.sh cmd r_$s.lua 140; echo; rm r_$s.lua; done
