#!/bin/bash
# kt.sh id w1 n1 w2 n2 : two resets from power-on on a fresh emulator
cd /c/SMRPG/smrpg-hunt-flowercheck; bash start.sh jp two_ready.bin >/dev/null
echo "twoRun('$1',$2,$3,$4,$5)" > kt.lua; bash run.sh cmd kt.lua 560 | tee logs/two_$1.txt
