# start.sh card : close the test emulator, put the card file in its save folder, start again
cd /c/SMRPG/smrpg-hunt-ffslot; bash run.sh stop >/dev/null 2>&1; sleep 1; rm -f saveram_private/*; cp img/$1 "saveram_private/Super Mario RPG (Japan).SaveRAM"; bash run.sh start jp | tr '\n' ' '
