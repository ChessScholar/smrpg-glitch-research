local function wpos(x,y,z) memory.write_u16_le(0x2000,x<<4,"SA1 BWRAM") memory.write_u16_le(0x2002,y<<4,"SA1 BWRAM") memory.write_u16_le(0x2004,z<<4,"SA1 BWRAM") end
ck("ckpt_010"); wpos(192,312,60); fa(40); fa(3,"D"); fa(200)
for i=1,40 do if controllable() then break end; press("A",2,20) end
fa(20,"U"); fa(10)
local st=memorysavestate.savecorestate()
for _,v in ipairs({0,0x01,0x02,0x04,0x08,0x20}) do
  memorysavestate.loadcorestate(st); evw(0x7045,v)
  local tr={}; local last=room()
  local function w(n,k) for j=1,n do fa(1,k); if room()~=last then tr[#tr+1]=string.format("%03X",room()); last=room() end end end
  w(2,"UB"); w(24,"U"); w(6); local x,y,z=pos(); tr[#tr+1]=string.format("(%d,%d,%d)",x,y,z); w(420)
  x,y,z=pos()
  out(string.format("7045=%02X:",v),table.concat(tr," "),"end",string.format("L%d",room()),x,y,z,string.format("now 7045=%02X",ev(0x7045)))
end
