#!/bin/bash
# play.sh TAG  : play the movie from power-on in its own emulator, own empty save folder, nothing pressing buttons
R=/c/SMRPG/smrpg-anycart-tas; W='C:\SMRPG\smrpg-anycart-tas'; t=$1; mkdir -p $R/play/sr_$t; rm -f $R/play/sr_$t/* $R/play/$t*.txt
Y="-e s/NOTHING/NOTHING/"; [ "$t" = p3 ] && Y='-e s/"SNES":.*SubBSNESv115+"/"SNES":"BSNESv115+"/'
sed "$Y" -e "s#smrpg-anycart-tas/saveram\"#smrpg-anycart-tas/play/sr_$t\"#g" $R/private_config.ini > $R/play/$t.ini
{ echo "TAG='$t'; S0=${S0:-61200}"; cat $R/watch.lua | sed 's/^local TAG=.*; local R=/local R=/'; } > $R/play/$t.lua
P=$(powershell -NoProfile -Command "(Start-Process -PassThru -WindowStyle Minimized '$W\\bizhawk\\EmuHawk.exe' -WorkingDirectory '$W\\bizhawk' -ArgumentList '--config=\"$W\\play\\$t.ini\"','--movie=\"$W\\movies\\${MV:-SMRPG_JP_Factory_first_save.bk2}\"','--lua=\"$W\\play\\$t.lua\"','\"$W\\jp.sfc\"').Id" | tr -d '\r'); echo "pid $P"
for i in $(seq ${TRY:-400}); do sleep 0.5; tasklist //FI "PID eq $P" | grep -q "$P" || break; done; tasklist //FI "PID eq $P" | grep -q "$P" && taskkill //F //PID $P; cat $R/play/$t.txt; ls -la $R/play/sr_$t
