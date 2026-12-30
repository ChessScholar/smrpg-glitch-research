# mk.sh name fill|- movie stop
SP=/c/SMRPG/scratch; W="C:/SMRPG/scratch"
SRC=/c/SMRPG/BizHawk-2.11.1-win-x64
D=$SP/inst/$1; rm -rf "$D"; mkdir -p "$D/out"
(cd "$SRC" && tar cf - --exclude=./config.ini --exclude=./SNES --exclude=./Movies --exclude=./ExternalTools --exclude=./Firmware .) | tar xf - -C "$D"
F=""; [ "$2" != - ] && F="$W/fills/$2.bin"
{ echo "OUT=\"$W/inst/$1/out\"; FILL=\"$F\"; STOP=$4; SMOKE=$4<9000; INV=false"; cat $SP/tools/run.lua; } > "$D/run.lua"
cp "$SP/in/$3" "$D/movie.bk2"
cd "$D" && exec ./EmuHawk.exe "--movie=$W/inst/$1/movie.bk2" "--lua=$W/inst/$1/run.lua" "$W/rom/smrpg_jp10.sfc" > "$D/out/stdout.txt" 2>&1
