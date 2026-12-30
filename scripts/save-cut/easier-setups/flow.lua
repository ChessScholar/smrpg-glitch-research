function sumok() local t=0 for i=0,0x7FB do t=t+memory.read_u8(i,D) end return (0xFFFF-t%65536)==memory.read_u16_le(0x7FC,D) end
-- title -> file select -> move -> load, stops in the field. mv = key to move from the default slot, or nil
function tofield(mv) for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if SHOTS then shot(SHOTS..'a') end; if mv then press(mv,3,60) end; if SHOTS then shot(SHOTS..'b') end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180) end
-- from a field state: wait w, jump on the block, open save menu, move, and stop before the final A
function presave(from,w,mv,empty,out) savestate.load(IO..from); fa(w); hold('Up',10); fa(4); hold('B',10); hold('B Up',9); fa(250); if mv then press(mv,3,30) end; if not empty then press('A',2,45); press('Up',2,20) end; savestate.save(IO..out) end
function fullsave(st) savestate.load(IO..st); hold('A',2); fa(8); return sram(0,0x7FE) end
-- scan resets, return list of passing instruction numbers
function scan(st,a,b,step) local ok={}; for n=a,b,step or 1 do resetat(st,2,n); if sumok() then ok[#ok+1]=n end end return ok end
