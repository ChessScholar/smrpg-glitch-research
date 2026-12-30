#!/bin/bash
# loop.sh dir seedA seedB : plays rounds in pieces of about 40 s until each has a hit
cd "$(dirname "$0")/$1"; shift; O=../early_$(basename $PWD).txt
for s in "$@"; do
 [ "$s" = keep ] || echo "client.speedmode(6400); pcall(function() client.frameskip(9) end); load(rd(R_..'rE.lua'))(); begin($s,10); go(35); pcall(function() client.frameskip(0) end)" > g.lua
 [ "$s" = keep ] && echo "client.speedmode(6400); pcall(function() client.frameskip(9) end); load(rd(R_..'rE.lua'))(); go(35); pcall(function() client.frameskip(0) end)" > g.lua
 for k in $(seq 40); do bash run.sh cmd g.lua 500 > last.txt; cat last.txt >> $O; echo >> $O; grep -q "HIT on\|problem\|no menu\|ERR\|TIMEOUT" last.txt && break
  echo "client.speedmode(6400); pcall(function() client.frameskip(9) end); load(rd(R_..'rE.lua'))(); go(35); pcall(function() client.frameskip(0) end)" > g.lua; done
done
