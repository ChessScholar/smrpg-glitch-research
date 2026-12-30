-- retry over a slot emptied by an early miss (008 over 044)
local a,v=chain('008_044.bin',6); P('3D4',v)
local w=6; if v=='70' then w=7; a,v=chain('008_044.bin',w); P('w7 3D4',v) end
resetat('yes.State',2,9124+0x200); P('1st reset, cut',cutof(sram(0,0x7FE))); fa(400); P('slot 1 first byte after boot',memory.read_u8(0,D),'7FE',memory.read_u8(0x7FE,D)); local s=sram(0,0x7FE); local d=0; for j=2,0x7FE do if s:byte(j)~=(j<=0x200 and NEW:byte(j) or OLD:byte(j)) then d=d+1 end end P('other bytes changed by boot:',d)
savestate.save(IO..'miss.State'); wr(IO..'miss.bin',sram(0,0x2000)); for i=1,5 do fa(70); press('Start',2,1); end shot('r1'); P(st())
