# one whole run from the two plain presets, no save states loaded: full.sh RUN
cd "$(dirname "$0")"; N=$1; L=full$N.log; rm -f $L
sed "s/^SEED=1;/SEED=$((N*1000+1));/" s1.lua > f_.lua; bash run.sh cmd f_.lua 180 | tee -a $L; sed "s/^SEED=101;/SEED=$((N*1000+2));/" s2.lua > f_.lua; bash run.sh cmd f_.lua 180 | tee -a $L
for k in 1 2 3 4; do echo "SEED=$((N*1000+10*k)); LIM=45; LO=29.22; HI=29.42; load(rd(R_..'loop.lua'))()" > f_.lua; bash run.sh cmd f_.lua 200 | tee -a $L; grep -q "DONE HIT" $L && break; done
