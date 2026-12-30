-- shorter Mario's Pad steps: NO extra camera save. slot 2 = new save, slots 3+4 = old save, slot 1 = target, refilled from slot 3 before every try
load(rd(R_..'pad.lua'))()
function movenew() loadwait(2); local ok,t=travel(); if not ok then P('lost on the map',t,room()); return end; local a=padwalk(); if a then store(2) end; P('new save: map',t,'| left of the block at',XL,'jumps',a,'| slot 2',cam(2)); plainreset() end
function stepback() local ty=R2(287,303); for i=1,60 do hold('Down',1); if py()>=ty then break end end; fa(R2(5,40)); hold('Up B',R2(3,10)); for i=1,70 do hold('Up',1); if mode()==0xC3 then break end end; fa(150); return mode()==0xC3 end
function moveold() loadwait(1); local ok,t=travel(); if not ok then P('lost on the map',t,room()); return end; local a=padwalk(); if a then store(3) end; P('old save: map',t,'| left of the block at',XL,'jumps',a,'| slot 3',cam(3)); plainreset()
 loadwait(3); local j=stepback(); if j then store(4) end; P('spare: load slot 3, step back, jump',j,'| slot 4',cam(4)); plainreset() end
function refill(sd) local h=lj(3,sd); store(1); P('  slot 1 refilled from slot 3',cam(1)); plainreset() end
