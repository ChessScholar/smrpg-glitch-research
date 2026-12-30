-- one human-like try per call set. MODEL 'tap' or 'one'; SD = spread of the A-Reset gap in ms
local MID=10110
function good1() local s=sram(0,0x7FE); local t=0; for i=1,0x7FC do t=t+s:byte(i) end; return (0xFFFF-t%65536)==s:byte(0x7FD)+256*s:byte(0x7FE), s:byte(0x3C3), math.floor(s:byte(0x453)/4)%2, s end
function setup(i) putsram(R_..'img/alone/on'..i..'.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/alone/on'..i..'.bin'); title(); savestate.save(IO..'fs'..i..'.State'); P('card',i,'cursor',cursor(),'mode',mode()) end
-- after A on the file: Up held; wait for the second landing, then B. returns height or -1
function humanhop(model,sdj) hold('A',2); local seen,land,air=false,nil,false; local n,on,left=0,false,math.random(0,6); local per=6+2*math.random(); local target
 while n<420 do n=n+1; local z=memory.read_u16_le(0x2004,D); local inroom=room()==337 and mode()==0xC0; if inroom and z>0 then seen=true end; if inroom and seen and z==0 and not land then land=n; target=land+7+math.floor(gauss()*sdj+0.5) end
  local b=false; if model=='tap' then if left<=0 then on=not on; left=math.max(1,math.floor(per/2+gauss()*0.8+0.5)) end; left=left-1; b=on and not (land and z>0x100) else b=target and n>=target and n<target+6 end
  hold(b and 'Up B' or 'Up',1); if land and mode()==0xC3 then break end end
 fa(150); return mode()==0xC3 and memory.read_u8(0x2004,D) or -1, land and (n-land) or -1 end
function when2(t) if t<=0 then return 0,0 elseif t<16.64 then return 1,math.floor(t*700) elseif t<26.77 then return 2,math.floor(9100*(t-16.64)/10.13) elseif t<32.1 then return 2,math.floor(MID+(t-29.335)/0.002578) else return 2,12500 end end
function rawreset(f,n) if f==0 then joypad.set({Reset=true}); emu.frameadvance() return end; if f>1 then hold('A',f-1) end; joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}) end
function onetry(i,model,sdj,mean,sd,forced) savestate.load(IO..'fs'..i..'.State'); local h=humanhop(model,sdj); if h<0 then return 'nohop',h,0 end
 nav(2,1); fa(math.random(0,20)); press('A',2,45); press('Up',2,20); fa(math.random(0,30)); local oh=memory.read_u8(0x3D4,D)
 local t=forced or (mean+sd*gauss()-16.64*math.random()); local f,n=when2(t); rawreset(f,n); fa(2); local ok,size,sw=good1()
 local r; if size==4 then r=ok and 'early' or 'broken-early' elseif ok and sw==1 then r='HIT' elseif ok then r='late' else r='empty' end return r,h,t,oh,n end
