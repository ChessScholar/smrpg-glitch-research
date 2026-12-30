function w8(a) return memory.read_u8(a,'WRAM') end
function hex(a,n) local s='' for i=0,n-1 do s=s..string.format('%02X ',w8(a+i)) end return s end
-- from the field with buttons only: X, Swap, lower member, right column, Down x N, A, B, B
function doswap(N,tag) press('X',3,100); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end
 if w8(0x91C+w8(0x928))~=7 then P('no Swap command'); return end
 press('A',3,110); if tag then shot(tag..'1') end; for i=1,ir(0x32)-2 do press('Down',2,8) end
 local b1,b2=hex(0x1F864,30),hex(0x1F882,29); press('A',2,12); press('Right',2,10); local r0=w8(0x92A)
 for i=1,N do press('Down',2,4) end; local r1=w8(0x92A); if tag then shot(tag..'2') end; press('A',2,40); if tag then shot(tag..'3') end
 for i=1,2 do press('B',2,70) end; fa(60); P('row',r0,'->',r1,'party',party(),'mode',string.format('%02X',mode())); P('gear  before',b1); P('gear  after ',hex(0x1F864,30)); P('items before',b2); P('items after ',hex(0x1F882,29)); if tag then shot(tag..'4') end end
