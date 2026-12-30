cd /c/SMRPG/smrpg-hunt-byhand/bz; SEED=$1; H="load(rd(R_..'pad.lua'))(); math.randomseed($SEED"
one(){ echo "$2" > ep_$SEED.lua; bash run.sh cmd ep_$SEED.lua ${3:-260} | tee -a pad_$SEED.txt; rm ep_$SEED.lua; }
rm -f pad_$SEED.txt
one a "$H); putsram(R_..'img/sloppy.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/sloppy.bin'); title(); P('RUN $SEED: card in, power on, cursor',cursor()); move(2); move(1)"
one b "$H+1); for _,t in ipairs{1,3,4} do copy(t,2) end"
for k in 1 2 3 4 5; do one c "$H+10*$k); local t0=os.time(); local n=0; while os.time()-t0<45 do n=n+1; local r=try(n,2,29.0,29.8); if r=='HIT' then swapcheck('p$SEED'); P('DONE HIT'); break end; if r=='late' or r=='erased' then local s=first(3)~=255 and 3 or 4; pick(s); LS=s; local h=humanhop('one',2); if h<0 then eyesB(2) end; store(1); P('  put the old save back from slot',s,cam(1)); plainreset() end end"; grep -q "DONE HIT" pad_$SEED.txt && break; done
