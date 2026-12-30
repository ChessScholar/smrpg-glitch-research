-- MODE: 'run' contiguous reset at RI ; 'scan' maps edges ; WO WN waits ; K1 K2 slot keys
local ok,err=pcall(function()
 local JP=SEL=='Left'; local K1,K2=JP and 'Left' or 'Up', JP and 'Right' or 'Down'
 local WO,WN=OW,NW
 function blk(a,n) local t=memory.read_bytes_as_array(a,n,D); local o={} for i=1,#t do o[i]=string.char(t[i]) end return table.concat(o) end
 function sum() local t=memory.read_bytes_as_array(0,0x7FE,D); local s=0 for i=1,0x7FC do s=s+t[i] end return (0xFFFF-s%65536)==t[0x7FD]+256*t[0x7FE] end
 function coins() return memory.read_u16_le(0x1F8AF,'WRAM') end
 function tofield(mv) for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if mv then press(mv,3,60) end; for i=1,8 do press('A',2,60); if ir(0x30)+256*ir(0x31)~=0 and w8(0xB)==0xC0 then break end end fa(180) end
 function room() return ir(0x30)+256*ir(0x31) end
 function approach() hold('Down',70); fa(120); for i=1,8 do hold('Up',10); if room()==337 then break end end fa(120); local n=0; while memory.read_u16_le(0x2000,D)/16>48.5 and n<60 do hold('Up Left',1); n=n+1 end; fa(10) end
 function jump(w) fa(w); hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(250) end
 function rst(n) joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end

 P('rom',gameinfo.getromname(),'card loaded as given',blk(0,0x2000)==rd(R..'bak\\'..CARD):sub(1,0x2000))
 local function menu(mv) if mv then press(mv,3,30) end; press('A',2,45); press('Up',2,20) end
 local function vals(mv,a,b,d) local s0=R..'out\\'..TAG..'_v.State'; savestate.save(s0); local o={}; local b0=blk(0,0x7FE)
  for w=a,b,d do savestate.load(s0); jump(w); if w8(0xB)==0xC3 then menu(mv); hold('A',2); fa(8); local n=blk(0,0x7FE); if n~=b0 then local t=0; for j=1,CUT do t=t+n:byte(j) end; o[#o+1]=string.format('%d:%d/%d',w,n:byte(0x3D5),t) else o[#o+1]=w..':same' end else o[#o+1]=w..':nomenu' end end; savestate.load(s0); return table.concat(o,' ') end
 tofield(K1); P('old loaded',st())
 if MODE=='vals' then P('OLD wait:3D4/sum to cut',vals(nil,0,VMAX,VS)) end
 jump(WO); menu(); hold('A',2); fa(200); wr(R..'out\\'..TAG..'_old.srm',blk(0,0x2000)); P('old re-saved sum',sum(),'3D4',memory.read_u8(0x3D4,D))
 joypad.set({Power=true}); emu.frameadvance(); tofield(K2); P('new loaded',st())
 if MODE=='vals' then P('NEW wait:3D4/sum to cut',vals(K1,0,VMAX,VS)); return end
 jump(WN); menu(K1)
 if MODE=='scan' then savestate.save(R..'out\\'..TAG..'_yes.State'); hold('A',2); fa(8); wr(R..'out\\'..TAG..'_new.srm',blk(0,0x2000)); P('clean save sum',sum(),'3D4',memory.read_u8(0x3D4,D))
  local f=io.open(R..'out\\'..TAG..'_scan.bin','wb'); for n=LO,HI,STEP do savestate.load(R..'out\\'..TAG..'_yes.State'); hold('A',1); rst(n); f:write(string.pack('<I4',n)..blk(0,0x2000)) end f:close(); return end
 hold('A',1); rst(RI); P('reset at',RI,'sum',sum()); wr(R..'out\\'..TAG..'.srm',blk(0,0x8000)); tofield(nil); P('slot1 first byte',memory.read_u8(0,D),'LOADED',st()); shot('loaded')
end); if not ok then P('ERR',err) end; P('END'); LOG:close(); client.exit()
