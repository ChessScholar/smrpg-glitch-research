cd /c/SMRPG/smrpg-hunt-byhand/bz; SEED=$1; H="load(rd(R_..'e2e.lua'))(); math.randomseed($SEED"
one(){ echo "$2" > e_$SEED.lua; bash run.sh cmd e_$SEED.lua ${3:-260} | tee -a e2e_$SEED.txt; rm e_$SEED.lua; }
rm -f e2e_$SEED.txt
one a "$H); putsram(R_..'img/sloppy.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/sloppy.bin'); title(); P('RUN $SEED: card in, power on, cursor',cursor()); fix(2); fix(1)"
one b "$H+1); for _,t in ipairs{1,3,4} do copy(t,2) end"
for k in 1 2 3 4 5; do one c "$H+10*$k); local t0=os.time(); local n=0; while os.time()-t0<45 do n=n+1; local r=try(n,2,29.0,29.8); if r=='HIT' then swapcheck('e$SEED'); P('DONE HIT'); break end; if r=='late' or r=='erased' then local s=first(3)~=255 and 3 or 4; pick(s); LS=s; local h=humanhop('one',2); if h<0 then eyesB(2) end; store(1); P('  put the old save back from slot',s,cam(1)); plainreset() end end"; grep -q "DONE HIT" e2e_$SEED.txt && break; done
