load(rd(R_..'human.lua'))()
function toBox2() goto_(660,872,60); goto_(640,866,60); fa(10) end
function toBlk2() goto_(662,872,60); goto_(688,869,90); fa(10) end
-- throw away the item in row r (0 = first)
function trash(r) for i=1,r do press('Down',2,10) end; press('A',2,40); press('Right',2,60); for i=1,14-r do press('Down',2,10) end; press('A',2,60) end
-- 3D4 (Mario's height when he touches the block) for a wait w from the state now, without keeping anything
function height(w) savestate.save(IO..'h.State'); fa(w); hopBlock(); local ok=mode()==0xC3; press('A',2,45); press('Up',2,20); press('A',2,150); local v; local s=memory.read_u8(0x7FE,D); v=memory.read_u8(s*0x800+0x3D4,D); savestate.load(IO..'h.State'); return v,ok,s end
