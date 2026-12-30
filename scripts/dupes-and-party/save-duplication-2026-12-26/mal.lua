load(rd(R_..'mon.lua'))()
RM=49
-- load the file in slot s, then hold Up and mash B until the save menu opens
function hopmenu(s,wait) nav(cursor(),s); LS=s; hold('A',2); for i=1,900 do fa(1); if room()==RM and mode()==0xC0 and i>250 then break end end; fa(wait or 60)
 for i=0,600 do if i%7<3 then hold('Up B',1) else hold('Up',1) end; if room()==RM and mode()==0xC3 then break end end; fa(150); return st() end
function ready(cardf,s,t) card(cardf); local r=hopmenu(s); setbytes(slot(t),slot(s)); nav(LS,t); LS=t; press('A',2,45); press('Up',2,20); savestate.save(IO..'rdy.State'); return r end
function at(f,i) savestate.load(IO..'rdy.State'); rawreset(f,i); fa(2); return ok(1),cutof(slot(1)) end
