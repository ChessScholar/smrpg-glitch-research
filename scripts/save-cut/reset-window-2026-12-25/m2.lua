on(); loadslot(2); fa(23)
local last={}; local seq={}
event.onmemorywrite(function(a,v) seq[#seq+1]=string.format('f%d:%02X',emu.framecount(),v or 0) end,0x00420C,'h1')
P('field before block'); hopBlock(); P('HDMAEN writes, open',#seq,'last',table.concat(seq,' ',math.max(1,#seq-11))); seq={}
move(1); press('A',2,45); press('Up',2,20); P('cursor+question',#seq,table.concat(seq,' ',math.max(1,#seq-5)))
local t={}; for ch=0,7 do local s='' for i=0,10 do s=s..string.format('%02X ',mainmemory and memory.read_u8(0x4300+ch*16+i,'System Bus') or 0) end t[#t+1]=ch..': '..s end; P(table.concat(t,'\n'))
