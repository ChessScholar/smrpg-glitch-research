#!/bin/bash
# whole routine from power-on, buttons and Resets only, jumps on the beat (spread 1.5 frames), Resets aimed by script at 29.0-29.8 ms like the earlier check
cd /c/SMRPG/smrpg-hunt-setups/bz; SEED=$1; H="load(rd(R_..'beat.lua'))(); BIAS=0; math.randomseed($SEED"
one(){ echo "$2" > e_$SEED.lua; bash run.sh cmd e_$SEED.lua ${3:-200} | tee -a e2e_beat_$SEED.txt; echo >> e2e_beat_$SEED.txt; rm e_$SEED.lua; }
rm -f e2e_beat_$SEED.txt
one a "$H); putsram(R_..'img/sloppy.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/sloppy.bin'); title(); P('RUN $SEED: card in, power on, cursor',cursor()); fix(2); fix(1)"
one b "$H+1); lj=function(s,sd) return (blj(s,1.5)) end; for _,t in ipairs{1,3,4} do copy(t,1.5) end"
for k in 1 2 3 4 5 6; do one c "$H+10*$k); lj=function(s,sd) return (blj(s,1.5)) end; local t0=os.time(); local n=0; while os.time()-t0<40 do n=n+1; local r=try(n,1.5,29.0,29.8); if r=='HIT' then swapcheck('b$SEED'); P('DONE HIT'); break end; if r=='late' or r=='erased' then local s=first(3)~=255 and 3 or 4; local h=blj(s,1.5); if h>=0 then store(1) end; P('  put the old save back from slot',s,cam(1)); plainreset() end end"; grep -q "DONE HIT" e2e_beat_$SEED.txt && break; done
