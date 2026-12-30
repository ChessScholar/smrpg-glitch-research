#!/bin/bash
# start|cmd file|stop  (own EmuHawk only, low priority)
R="/c/SMRPG/smrpg-hunt-realreset"; W='C:\SMRPG\smrpg-hunt-realreset'
case $1 in
start) rm -f "$R/io/cmd.lua"; rm -f "$R/io/"*.txt; powershell -NoProfile -Command "(Start-Process -PassThru -WindowStyle Minimized '$W\\bizhawk\\EmuHawk.exe' -WorkingDirectory '$W\\bizhawk' -ArgumentList '--config=\"$W\\private_config.ini\"','--lua=\"$W\\repl.lua\"','\"$W\\${2:-jp}.sfc\"').Id" | tr -d '\r' > "$R/pid"; for i in $(seq 60); do [ -f "$R/io/ready.txt" ] && break; sleep 1; done; powershell -NoProfile -Command "(Get-Process -Id $(cat "$R/pid")).PriorityClass='BelowNormal'"; cat "$R/io/ready.txt" "$R/pid";;
cmd) rm -f "$R/io/out.txt"; cp "$2" "$R/io/cmd.tmp"; mv "$R/io/cmd.tmp" "$R/io/cmd.lua"; for i in $(seq ${3:-100}); do [ -f "$R/io/out.txt" ] && break; sleep 0.5; done; cat "$R/io/out.txt" 2>/dev/null || echo TIMEOUT;;
stop) echo "client.exit()" > "$R/exit.lua"; cp "$R/exit.lua" "$R/io/cmd.lua"; P=$(cat "$R/pid"); for i in $(seq 12); do tasklist //FI "PID eq $P" | grep -q "$P" || break; sleep 0.5; done; tasklist //FI "PID eq $P" | grep -q "$P" && taskkill //F //PID $P; rm -f "$R/pid";;
esac
