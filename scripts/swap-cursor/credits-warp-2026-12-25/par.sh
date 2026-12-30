# run several one-minute scripts side by side, never more than 6 emulators on the PC in total
o=$(tasklist | grep -ciE "python.exe|EmuHawk"); r=$((6-o)); [ $r -lt 1 ] && r=1; [ $r -gt 3 ] && r=3; echo "others $o, running $r at a time"
printf '%s\n' "$@" | xargs -P $r -I{} sh -c 'timeout 58 python {} > "../out/log_$(echo {} | tr " " _).txt" 2>&1'
for a in "$@"; do grep -v "Map_\|log keys" "../out/log_$(echo $a | tr ' ' _).txt" | cut -c1-${W:-330}; done
