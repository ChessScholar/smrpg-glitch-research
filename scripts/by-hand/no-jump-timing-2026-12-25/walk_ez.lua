-- everyday walk: Up a bit, Left until clearly left of the block, a step down, Right until in front, Up + one B. no exact spots
load(rd(R_..'ng.lua'))()
function padwalk() hold('Up',R2(75,110)); fa(R2(3,25)); XL=''
 for t=1,6 do hold('Left',R2(110,200)); XL=XL..px()..','..py()..' '; if px()<=152 then break end; hold(t%2==1 and 'Up' or 'Down',R2(8,20)) end
 for a=1,7 do fa(R2(3,25)); for i=1,R2(8,30) do if py()>=R2(289,303) then break end; hold('Down',1) end; fa(R2(3,20)); local tx=160+R2(-8,8); for k=1,120 do local x=px(); if math.abs(x-tx)<=1 then break end; hold(x<tx and 'Right' or 'Left',1) end
  fa(R2(5,30)); XL=XL..'jump from '..px()..','..py()..' '; if py()>=287 then hold('Up B',R2(3,10)); for i=1,70 do hold('Up',1); if mode()==0xC3 then break end end end; fa(150); if mode()==0xC3 then return a end; if py()>303 then hold('Up',R2(4,10)) end end; return nil end
