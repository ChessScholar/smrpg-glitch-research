load(rd(R_..'elib.lua'))()
function look1() if slot(1):byte(1)==255 or not ok(1) then return 'empty' end; local s=slot(1); local r=s:byte(0x3C1)+256*s:byte(0x3C2); if s:byte(1)==2 and r==0x31 then return 'HIT' elseif r==0x31 then return 'early' else return 'late' end end
