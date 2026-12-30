-- polls io/cmd.lua, runs it, writes io/out.txt ; only touches this folder
local R=[[C:\SMRPG\smrpg-anycart-tas\]]
IO=R..'io\\'
function rd(p) local f=io.open(p,'rb'); if not f then return nil end local s=f:read('*a'); f:close(); return s end
function wr(p,s) local f=io.open(p,'wb'); f:write(s); f:close() end
local function boot() local s=rd(R..'helpers.lua'); local f,e=load(s); if not f then wr(IO..'err.txt','compile '..tostring(e)) return end; local ok,x=pcall(f); if not ok then wr(IO..'err.txt','run '..tostring(x)) end end
pcall(boot); wr(IO..'ready.txt','ok')
while true do
  local s=rd(IO..'cmd.lua')
  if s then os.remove(IO..'cmd.lua'); OUTB_={}; client.unpause()
    P=function(...) local t={...}; for i=1,select('#',...) do t[i]=tostring(t[i]) end OUTB_[#OUTB_+1]=table.concat(t,' ') end
    boot(); local f,e=load(s); local ok,err; if f then ok,err=pcall(f) else err=e end
    if err then P('ERR',err) end
    wr(IO..'out.tmp',table.concat(OUTB_,'\n')); os.remove(IO..'out.txt'); os.rename(IO..'out.tmp',IO..'out.txt')
  end
  client.pause(); emu.yield()
end
