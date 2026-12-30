-- two resets into the never-used slot 2: 1st from the untouched save (cut C1), then the shop trade, 2nd from the traded save. MODE scan|run
local ok,err=pcall(function()
 IO=R..'out\\'; local s_=shot; dofile(R..'ffh.lua'); shot=function(n) s_(n) end
 local function rst(n) hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
 local function T1() for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if memory.read_u8(0x7FE,D)==1 then press('Left',3,40) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180) end
 power(); T1(); fa(WA); hopBlock(); press('Right',3,30)
 if MODE=='scan' then savestate.save(IO..TAG..'_a.State'); hold('A',2); fa(60); wr(IO..TAG..'_A.bin',slotbytes(2)); for n=N1-15,N1+15 do savestate.load(IO..TAG..'_a.State'); rst(n); local s=slotbytes(2); if s:sub(0x44E,0x452)==string.rep(string.char(0),5) and s:sub(0x453,0x7FE)==string.rep(string.char(255),0x7FE-0x452) then P('cut 452 at',n); FN=FN or n end end; N1=FN or N1; savestate.load(IO..TAG..'_a.State') end
 rst(N1); local a=slotbytes(2); P('after reset 1: sum ok',sumokS(2),'3D4',string.format('%02X',a:byte(0x3D5)),'bytes 44C-455',(a:sub(0x44D,0x456):gsub('.',function(c) return string.format('%02X ',c:byte()) end)))
 wr(IO..TAG..'_1.bin',a); T1(); P('slot 1:',st(),inv(),'slot 2 byte 0',string.format('%02X',memory.read_u8(0x800,D)))
 goto_(176,661,90); fa(20); buyTrip(ROWS); saveSlot(1,true); P('saved slot 1, sum ok',sumokS(1),'coins',coins()); power(); T1(); fa(WB); hopBlock(); press('Right',3,30); local b=slotbytes(2); P('slot 2 kept since reset 1 (all but byte 0)',b:sub(2)==a:sub(2))
 if MODE=='scan' then savestate.save(IO..TAG..'_b.State'); hold('A',2); fa(60); wr(IO..TAG..'_B.bin',slotbytes(2)); local last; for n=LO,HI,STEP do savestate.load(IO..TAG..'_b.State'); rst(n); local s=slotbytes(2); local hi=0; for j=1,0x7FE do if s:byte(j)~=b:byte(j) then hi=j end end; local q=tostring(sumokS(2)); if q~=last then P('reset 2 from',n,'sum ok',q,'last changed byte',string.format('%X',hi-1)); last=q end end; P('last',HI); return end
 rst(N2); P('after reset 2 at',N2,'sum ok',sumokS(2)); wr(IO..TAG..'.srm',sram(0,0x8000))
 for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150); if memory.read_u8(0x7FE,D)~=1 then press('Right',3,40) end; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end fa(180); P('loaded:',st(),inv())
 press('X',3,100); local i=0; while w8(0x91C+w8(0x928))~=7 and i<12 do press('Down',3,14); i=i+1 end; P('Swap command',w8(0x91C+w8(0x928))==7); press('A',3,110); shot('swap'); P('swap screen members',w8(0x925))
end); if not ok then P('ERR',err) end; P('END'); LOG:close(); client.exit()
