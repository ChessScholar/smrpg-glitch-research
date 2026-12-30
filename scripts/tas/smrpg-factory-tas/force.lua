-- FORCED: starting contents of slot 1 edited, everything else as in the movie. Which Reset instructions give a file that loads?
local t0=os.clock(); math.randomseed(12345)
local function fill(k) local t={}; for i=0,0x7FD do t[i]= k=='R' and math.random(0,255) or k end; t[0]=0xFF; return t end
local list={{'FF',255},{'00',0},{'55',0x55},{'60',0x60},{'AA',0xAA},{'random 1','R'},{'random 2','R'},{'random 3','R'}}
for _,q in ipairs(list) do local F=fill(q[2]); savestate.load(IO..'b_a1.State'); for i=0,0x7FD do memory.write_u8(i,F[i],D) end; savestate.save(IO..'force.State')
 local hits={}; for n=9080,9240 do savestate.load(IO..'force.State'); rstR(n); if sumokS(1) then hits[#hits+1]=n end end
 savestate.load(IO..'force.State'); rstR(9232); local s460=memory.read_u8(0x460,D); P(q[1],'Resets that load, 9080-9240:',#hits,table.concat(hits,','),'| at 9232 sum ok',sumokS(1),'byte 460',string.format('%02X',s460))
 if q[1]=='00' or q[1]=='random 1' then for i=1,90 do hold('Start',2); fa(4) end; fa(200); shot('force_'..q[1]:gsub(' ','')) end
 if os.clock()-t0>70 then P('time') break end end
P('secs',os.clock()-t0)
