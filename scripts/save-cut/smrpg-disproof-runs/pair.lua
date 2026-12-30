-- MODE: 'run' contiguous reset at RI ; 'scan' maps edges ; WO WN waits ; K1 K2 slot keys
local ok,err=pcall(function()
 local JP=SEL=='Left'; local K1,K2=JP and 'Left' or 'Up', JP and 'Right' or 'Down'
 local WO,WN=8,JP and 27 or 29
 function blk(a,n) local t=memory.read_bytes_as_array(a,n,D); local o={} for i=1,#t do o[i]=string.char(t[i]) end return table.concat(o) end
 function sum() local t=memory.read_bytes_as_array(0,0x7FE,D); local s=0 for i=1,0x7FC do s=s+t[i] end return (0xFFFF-s%65536)==t[0x7FD]+256*t[0x7FE] end
 function coins() return memory.read_u16_le(0x1F8AF,'WRAM') end
 function tofield(mv) for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if mv then press(mv,3,60) end; for i=1,8 do press('A',2,60); if ir(0x30)+256*ir(0x31)~=0 and w8(0xB)==0xC0 then break end end fa(180) end
 function room() return ir(0x30)+256*ir(0x31) end
 function approach() hold('Down',70); fa(120); for i=1,8 do hold('Up',10); if room()==337 then break end end fa(120); local n=0; while memory.read_u16_le(0x2000,D)/16>48.5 and n<60 do hold('Up Left',1); n=n+1 end; fa(10) end
 function jump(w) fa(w); hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(250) end
 function rst(n) joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
 P('rom',gameinfo.getromname(),'card loaded as given',blk(0,0x2000)==rd(R..'bak\\c2.bin'):sub(1,0x2000))
 tofield(K1); P('old loaded',st()); approach(); jump(WO); press('A',2,45); press('Up',2,20); hold('A',2); fa(200)
 wr(R..'out\\'..TAG..'_old.srm',blk(0,0x2000)); P('old re-saved sum',sum())
 joypad.set({Power=true}); emu.frameadvance(); tofield(K2); P('new loaded',st()); approach(); jump(WN); press(K1,3,30); press('A',2,45); press('Up',2,20)
 if MODE=='scan' then
  savestate.save(R..'out\\'..TAG..'_yes.State'); hold('A',2); fa(8); wr(R..'out\\'..TAG..'_new.srm',blk(0,0x2000)); P('clean save sum',sum())
  local f=io.open(R..'out\\'..TAG..'_scan.bin','wb')
  for n=LO,HI,STEP do savestate.load(R..'out\\'..TAG..'_yes.State'); hold('A',1); rst(n); f:write(string.pack('<I4',n)..blk(0,0x2000)) end f:close()
 elseif MODE=='retry' then
  hold('A',1); rst(RI); P('miss at',RI,'sum',sum()); wr(R..'out\\'..TAG..'_miss.srm',blk(0,0x2000))
  for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); shot('select'); P('first byte after file select',memory.read_u8(0,D)); wr(R..'out\\'..TAG..'_sel.srm',blk(0,0x2000))
  joypad.set({Power=true}); emu.frameadvance(); tofield(KR or K2); P('retry: new loaded',st()); approach(); jump(WN); press(K1,3,30); shot('retrymenu')
  local s0=R..'out\\'..TAG..'_r.State'; savestate.save(s0); local b0=blk(0,0x7FE); local fr
  hold('A',1); for i=2,60 do emu.frameadvance(); if blk(0,0x7FE)~=b0 then fr=i; break end end
  if not fr then shot('noprompt') end; fa(8); wr(R..'out\\'..TAG..'_rnew.srm',blk(0,0x2000)); P('slot changes on frame',fr,'clean sum',sum())
  local function go(f,n) savestate.load(s0); hold('A',math.min(f-1,2)); if f==3 then hold('A',0) end; if f<=2 then rst(n) else joypad.set({Reset=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end end
  if fr then local good={}; for _,f in ipairs({1,2,3}) do for n=8000,12500,25 do go(f,n); if sum() and memory.read_u8(0,D)~=255 and memory.read_u8(0x3C2,D)==3 and math.floor(memory.read_u8(0x452,D)/4)%2==1 then good[#good+1]=f..':'..n end end end
   P('passing (frame:instr)',#good,good[1],good[2],good[3],good[4],good[#good])
   for _,g in ipairs({good[1],good[#good]}) do local f,n=g:match('(%d+):(%d+)'); go(tonumber(f),tonumber(n)); tofield(nil); P('retry reset',g,'first byte',memory.read_u8(0,D),st()) end end
 else
  hold('A',1); rst(RI); wr(R..'out\\'..TAG..'.srm',blk(0,0x8000)); P('after reset',st(),'sum',sum())
  tofield(nil); P('slot1 first byte',memory.read_u8(0,D)); wr(R..'out\\'..TAG..'_boot.srm',blk(0,0x8000)); P('loaded',st()); shot('loaded')
  if flag(0x7062,2)==1 and w8(0xB)==0xC0 and ir(0x32)==3 and memory.read_u8(0,D)~=255 then
   press('X',3,100); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end; press('A',3,110)
   for i=1,ir(0x32)-2 do press('Down',2,8) end
   P('gear  before',hex(0x1F864,30)); P('items before',hex(0x1F882,29)); press('A',2,12); press('Right',2,10); for i=1,172 do press('Down',2,4) end; press('A',2,40); for i=1,2 do press('B',2,70) end; fa(60)
   P('swapped',st()); P('gear  after ',hex(0x1F864,30)); P('items after ',hex(0x1F882,29)); shot('after')
  end
 end
end); if not ok then P('ERR',err) end; P('END'); LOG:close(); client.exit()
