-- fast human-like Resets on the 40 jumps: gap normal 37.7 ms (spread 10), pad phase random
load(rd(R_..'swap2.lua'))(); load(rd(R_..'rt.lua'))(); math.randomseed(SEED); local C,n,L={},0,{}; local t0=os.time(); local since,first=0,nil
while os.time()-t0<LIM do n=n+1; savestate.load(IO..'z'..math.random(1,40)..'.State'); local t=37.7+10*gauss()-16.64*math.random(); local f,k=when2(t); rawreset(f,k); fa(2); local ok,size,sw=good1(); local lv,stars=memory.read_u8(0,D),memory.read_u8(0x4C5,D)
 local r; if size==4 then r=ok and 'early' or 'empty (early part)' elseif ok and sw==1 then r='HIT' elseif ok then r='late' else r='empty (late part)' end; if ok then r=r..' LV'..lv..' stars '..stars end; C[r]=(C[r] or 0)+1; if r:sub(1,3)=='HIT' then L[#L+1]=n end end
for k,v in pairs(C) do P(k,v) end P('tries',n,'hits at',table.concat(L,' '))
