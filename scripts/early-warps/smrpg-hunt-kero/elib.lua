load(rd(R_..'r.lua'))(); client.speedmode(6400)
function spot() return memory.read_u8(0x9E5,'WRAM') end
function mvm(d) local a=spot(); for i=1,3 do press(d,6,150); if spot()~=a then break end end return spot() end
function toKingdom() for _,q in ipairs{{'Up Left',14},{'Up',42},{'Right',14},{'Up',56},{'Left',14},{'Up Left',14},{'Up',98},{'Up Left',14},{'Left',14},{'Up',40}} do hold(q[1]..' Y',q[2]); if mode()==0xC3 then break end end; fa(250); return mode()==0xC3 end
