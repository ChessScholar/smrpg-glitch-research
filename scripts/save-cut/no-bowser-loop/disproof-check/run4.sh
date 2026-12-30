#!/bin/bash
# run4.sh jp|us n1,n2,... : fresh emulator, card from the file only, chain of laps
R="/c/SMRPG/smrpg-hunt-flowercheck"; cd $R
[ -f pid ] && bash run.sh stop >/dev/null 2>&1; sleep 1
cp img/001only.bin "saveram_private/Super Mario RPG (Japan).SaveRAM"; cp img/001only.bin saveram_private/us.SaveRAM; rm -f saveram_private/*.bak
bash run.sh start $1 | tr '\n' ' '; echo "chainRun{$2}" > run4.lua; bash run.sh cmd run4.lua 1160
