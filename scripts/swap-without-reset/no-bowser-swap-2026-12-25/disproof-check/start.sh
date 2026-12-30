#!/bin/bash
# start.sh jp|us card : close the test emulator, put the card file in its save folder, start again
cd /c/SMRPG/smrpg-hunt-flowercheck; [ -f pid ] && bash run.sh stop >/dev/null 2>&1; sleep 1
rm -f saveram_private/*.bak; cp "img/$2" "saveram_private/Super Mario RPG (Japan).SaveRAM"; cp "img/$2" saveram_private/us.SaveRAM; bash run.sh start $1 | tr '\n' ' '
