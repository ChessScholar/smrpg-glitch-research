-- one night at the Moleville inn from the doorway spot (80,133), then back out of the room and in again
function fl(a,n) local s='' for i=0,n-1 do s=s..string.format('%02X ',memory.read_u8(0x3000+a-0x7000+i,D)) end return s end
function innstay() hold('Right',30); fa(4); hold('Up Right',4); fa(4); local c=coins(); for i=1,12 do press('A',2,75); if coins()<c then break end end; fa(500); for i=1,4 do if mode()==0xC0 then break end fa(60) end end
function reenter() for t=1,12 do hold('Down Left',12); hold('Down',12); hold('Left',10); if room()~=337 then break end end; fa(120); for i=1,8 do hold('Up',10); if room()==337 then break end end fa(120) end
