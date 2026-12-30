-- A: does the field (objects, scripts, timers) keep running while the pause menu is open?
for _,c in ipairs{"ckpt_002","ckpt_013","ckpt_045"} do
  ck(c); fa(30)
  local function snap() return memory.read_bytes_as_array(0x2000,0x1200,"SA1 BWRAM") end
  local function d(a,b) local n,t=0,{} for i=1,#a do if a[i]~=b[i] then n=n+1 if #t<12 then t[#t+1]=string.format("%04X",0x2000+i-1) end end end return n,table.concat(t," ") end
  local a=snap(); fa(40); local n0,l0=d(a,snap())
  fa(2,"X"); local open=-1
  for i=1,60 do fa(1); if w8(0x0B)==0xC3 then open=i break end end
  fa(60); a=snap(); fa(200); local n1,l1=d(a,snap())
  out(c,string.format("L%d",room()),"field 40f diffs",n0,"| menu open after",open,"3178",i8(0x178),"| in menu 200f diffs",n1,l1)
end
