-- find which waits give which value, from the doorway approach (h states), old file and new file
local o={}; for w=6,30 do presave('h015.State',w,'Left',false,'tmp.State'); local s=fullsave('tmp.State'); o[#o+1]=w..':'..string.format('%02X/%02X',s:byte(0x3D5),s:byte(0x3E1)) end P(table.concat(o,' '))
