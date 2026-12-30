load(rd(R_..'lookE.lua'))(); client.speedmode(6400); math.randomseed(SEED); for i=1,30 do math.random() end
for _,sd in ipairs{10,20} do local c={HIT=0,early=0,empty=0,late=0}; local T=os.time(); local k=0; while k<150 and os.time()-T<20 do k=k+1; savestate.load(IO..'yesE.State'); rawtry(36+sd*gauss()); fa(1); local r=look1(); c[r]=c[r]+1 end
 P('spread',sd,'tries',k,'hit',c.HIT,'early',c.early,'empty',c.empty,'late',c.late) end
