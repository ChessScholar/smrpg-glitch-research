-- whole route from power-on. img = save card (slot1 late, slot2 early, slot3 spare late). No memory write after the first line.
function chain(img,w,n,tag)
  putsram(R_..'img\\'..img); OLD=rd(R_..'img\\'..img):sub(1,0x7FE)
  joypad.set({Power=true}); emu.frameadvance(); for i=1,16 do fa(70); if i>3 then press('Start',2,1) end end; fa(60)
  local a=st(); fa(w); hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(250); press(SEL or 'Left',3,30); press('A',2,45); press('Up',2,20); savestate.save(IO..'yes.State')
  hold('A',2); fa(6); NEW=sram(0,0x7FE); wr(IO..'sram.bin',sram(0,0x2000)); local v=string.format('%02X',NEW:byte(0x3D5))
  if not n then return a,v end
  resetat('yes.State',2,n); local c=cutof(sram(0,0x7FE)); playon(); fa(60); local fb=memory.read_u8(0,D); press('A',2,60); press('A',2,100); fa(260)
  P('w',w,'reset at',n,'3D4',v,'cut',c,'slot byte',fb,'|',st()); if fb~=255 and flag(0x7062,2)==1 then doswap(172,tag) end end
