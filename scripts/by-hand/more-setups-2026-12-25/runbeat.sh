#!/bin/bash
# A: 5 old saves made with B on the beat; B: 8 new jumps on each, stopped at the last Yes; C: random Resets on those, no aiming
cd /c/SMRPG/smrpg-hunt-setups/bz; L=beat_log.txt; SD=${1:-1.5}; H="load(rd(R_..'beat.lua'))(); BIAS=0"
c(){ echo "$2" > q_$1.lua; bash run.sh cmd q_$1.lua ${3:-130} | sed 's/ P/\nP/g' >> $L; echo >> $L; rm q_$1.lua; }
c a "$H; math.randomseed(22); pw('on0.bin'); savestate.save(IO..'fsA.State'); for i=1,5 do savestate.load(IO..'fsA.State'); fa(math.random(1,40)); local h=blj(1,$SD); if h>=0 then store(1); dump('bo'..i..'.bin'); P('old save',i,cam(1)) else P('old save',i,'no jump') end end"
for i in 1 2 3 4 5; do c b "$H; math.randomseed(30+$i); if rd(R_..'img/bo$i.bin') then pw('bo$i.bin'); savestate.save(IO..'fsB.State'); local t={}; for j=1,8 do savestate.load(IO..'fsB.State'); fa(math.random(1,40)); local h=blj(2,$SD); if h>=0 then nav(2,1); fa(math.random(0,20)); press('A',2,45); press('Up',2,20); fa(math.random(0,30)); savestate.save(IO..'y$i'..'_'..j..'.State'); t[#t+1]=string.format('%02X',h) else t[#t+1]='none' end end; P('new jumps on card $i, old',cam(1),'new',table.concat(t,' ')) end"; done
echo prepared >> $L
