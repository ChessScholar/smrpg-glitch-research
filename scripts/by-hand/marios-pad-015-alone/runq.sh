cd /c/SMRPG/smrpg-hunt-byhand/bz; SEED=$1; H="load(rd(R_..'padq.lua'))(); math.randomseed($SEED"
one(){ echo "$2" > eq_$SEED.lua; bash run.sh cmd eq_$SEED.lua ${3:-260} | tee -a padq_$SEED.txt; echo >> padq_$SEED.txt; rm eq_$SEED.lua; }
rm -f padq_$SEED.txt
one a "$H); putsram(R_..'img/sloppy.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/sloppy.bin'); title(); P('RUN $SEED: card in, power on, cursor',cursor()); movenew(); moveold()"
for k in 1 2 3 4 5 6; do one c "$H+10*$k); local t0=os.time(); local n=0; while os.time()-t0<40 do n=n+1; refill(2); local r=try(n,2,29.0,29.8); while r=='early' do r=try(n,2,29.0,29.8) end; if r=='HIT' then swapcheck('q$SEED'); P('DONE HIT'); break end end"; grep -q "DONE HIT" padq_$SEED.txt && break; done
