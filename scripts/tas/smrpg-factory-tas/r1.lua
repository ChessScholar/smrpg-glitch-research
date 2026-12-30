-- replay ChessScholar's movie inputs from power-on, note every room change, save checkpoints
client.reboot_core()
local f=io.open(IO..'replay.log','w'); f:write('start frame '..emu.framecount()..' FF '..fillinfo()..'\n'); local last=''; local chk={[17060]=1,[60000]=1,[99000]=1,[130000]=1,[150000]=1,[165000]=1,[171950]=1,[172500]=1,[174780]=1,[176700]=1}
movieinp(1,1); while emu.framecount()<176846 do movieinp(emu.framecount()+1,emu.framecount()+1); local n=emu.framecount()
 if mode()==0xC0 or n%2000==0 then local r=string.format('%03X',room()); if r~=last then f:write(n..' '..r..' '..party()..' coins '..coins()..'\n'); f:flush(); last=r end end
 if chk[n] then savestate.save(IO..'m'..n..'.State') end end
savestate.save(IO..'m176846.State'); f:write('done '..st()..'\n'); f:close(); P('done',st())
