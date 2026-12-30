#!/bin/bash
# launch.sh N: start hunt node hN (JP ROM, own SaveRAM folder)
H='C:\SMRPG\SMRPG-LazyLocke\bot\hunt'; B='C:\SMRPG\BizHawk-2.11.1-win-x64'
rm -f node_h$1/done.txt
powershell -NoProfile -Command "(Start-Process -FilePath '$B\EmuHawk.exe' -WorkingDirectory '$B' -ArgumentList '--config=\"$H\hunt_config.ini\"','--lua=\"$H\stub_h$1.lua\"','\"C:\SMRPG\SMRPG-LazyLocke\bot\rom\SMRPG_J_bot.sfc\"' -PassThru).Id" >> pids.txt
