#!/bin/bash
# run1.sh TAG rom(jp|us) RI|nil WAIT [script] [srm]
SP="C:/SMRPG/scratch"; R="$SP/r"; W='C:\SMRPG\scratch\r\'
rm -f "$R/save/"*; mkdir -p "$R/save"; C="${6:-$R/bak/card.bin}"; for n in "$2" "Super Mario RPG (Japan)" "Super Mario RPG - Legend of the Seven Stars (USA)"; do cp "$C" "$R/save/$n.SaveRAM"; done
[ $2 = jp ] && S=Left || S=Up
{ echo "$EX R=[[$W]]; TAG='$1'; RI=$3; WAIT=$4; SEL='$S'"; echo "dofile(R..'lib.lua'); dofile(R..'${5:-main.lua}')"; } > "$R/go.lua"; rm -f "$R/out/$1.txt"
P=$(powershell -NoProfile -Command "(Start-Process -PassThru -WindowStyle Minimized '${W}biz\\EmuHawk.exe' -WorkingDirectory '${W}biz' -ArgumentList '--config=\"${W}cfg.ini\"','--lua=\"${W}go.lua\"','\"${W}$2.sfc\"').Id" | tr -d '\r')
for i in $(seq 560); do sleep 1; tasklist //FI "PID eq $P" | grep -q "$P" || break; done
tasklist //FI "PID eq $P" | grep -q "$P" && { echo "timeout, killing $P"; taskkill //F //PID $P; }
echo "== $1 (${i}s)"; cat "$R/out/$1.txt"; ls "$R/save"
