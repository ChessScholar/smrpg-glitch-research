-- watcher only: never sets a button. CFG_* are written on top by mk.sh
local out=io.open(OUT.."/log.txt","w")
local function L(s) out:write(s.."\n"); out:flush() end
client.SetSoundOn(false); client.enablerewind(false)
L("start framecount "..emu.framecount().." mode "..movie.mode().." len "..movie.length().." rerec "..tostring(movie.getrerecordcount()).." state "..tostring(movie.startsfromsavestate()).." sram "..tostring(movie.startsfromsaveram()))
L("rom "..gameinfo.getromname().." "..gameinfo.getromhash().." bizhawk "..client.getversion())
local ds={} ; for _,v in pairs(memory.getmemorydomainlist()) do ds[#ds+1]=v end; L("domains "..table.concat(ds,","))
local N=memory.getmemorydomainsize("CARTRAM")
L("initial CARTRAM "..N.." sha "..memory.hash_region(0,N,"CARTRAM").." first "..memory.read_u8(0,"CARTRAM").." wram "..memory.hash_region(0,0x20000,"WRAM"))
do local f=io.open(OUT.."/cart1.bin","wb"); local b=memory.read_bytes_as_array(0,N,"CARTRAM"); local t={}; for i=1,N do t[i]=string.char(b[i]) end; f:write(table.concat(t)); f:close() end
if false then
  if emu.framecount()~=0 then L("ABORT not frame 0"); client.exit() end
  local f=io.open(FILL,"rb"); local d=f:read("*a"); f:close()
  for i=0,N-1 do memory.write_u8(i,string.byte(d,i+1),"CARTRAM") end
  local bad=0; for i=0,N-1 do if memory.read_u8(i,"CARTRAM")~=string.byte(d,i+1) then bad=bad+1 end end
  L("filled, mismatches "..bad.." sha "..memory.hash_region(0,N,"CARTRAM"))
end
local function slots()
  local t={}
  for s=0,3 do local b=memory.read_bytes_as_array(s*0x800,0x800,"CARTRAM"); local sum=0
    for i=1,0x7FC do sum=sum+b[i] end
    sum=(sum+b[0x7FD]+b[0x7FE]*256)%65536
    t[#t+1]=string.format("%s%03X p%d",sum==0xFFFF and "ok" or "--",b[0x3C1]+b[0x3C2]*256,b[0x3C3]) end
  return table.concat(t," | ")
end
local shots={}; for _,f in ipairs({6700,6821,7300,8000,61000,69300,70600,94932,95100,115300,121950,124964,125200,137182,147097,163454,168300,170300,172910,178091,178646,178760,179044,180000,197100,205000,210500}) do shots[f]=true end
for f=6830,7600,35 do if SMOKE then shots[f]=true end end
for f=209888,209906 do shots[f]=true end
client.speedmode(6400); emu.limitframerate(false); client.unpause()
if INV then client.invisibleemulation(true) end
local room,sh=-1,""
while true do
  emu.frameadvance()
  local f=emu.framecount()
  local r=memory.read_u16_le(0x30,"SA1 IRAM")
  if r~=room then room=r; L(string.format("R %d %03X %s",f,r,string.sub(memory.hash_region(0,0x20000,"WRAM"),1,12))) end
  if f%30==0 then local h=memory.hash_region(0,0x2000,"CARTRAM"); if h~=sh then sh=h; L("S "..f.." "..slots()) end end
  if f%5000==0 or f==210500 then L(string.format("H %d t%d %s %s",f,os.time()%100000,string.sub(memory.hash_region(0,0x20000,"WRAM"),1,12),string.sub(memory.hash_region(0,N,"CARTRAM"),1,12))) end
  if shots[f+3] then if INV then client.invisibleemulation(false) end; client.speedmode(100); emu.limitframerate(true) end
  if shots[f] then client.screenshot(OUT.."/s"..f..".png"); if not (shots[f+1] or shots[f+2] or shots[f+3]) then client.speedmode(6400); emu.limitframerate(false); if INV then client.invisibleemulation(true) end end end
  if f==210500 then for _,d in ipairs({"WRAM","CARTRAM","SA1 IRAM"}) do local n=memory.getmemorydomainsize(d); local b=memory.read_bytes_as_array(0,n,d); local t={}; for i=1,n do t[i]=string.char(b[i]) end; local h=io.open(OUT.."/end_"..d..".bin","wb"); h:write(table.concat(t)); h:close() end end
  if f>=210600 or f>=STOP then L("END "..f.." mode "..movie.mode()); break end
end
out:close(); client.exit()
