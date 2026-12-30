load(rd(R_..'lookE.lua'))(); client.speedmode(6400); local last,a=nil,nil; local cnt={}
for n=N0,N1,50 do savestate.load(IO..'yesE.State'); hold('A',1); joypad.set({Reset=true,['P1 A']=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}); fa(1); local r=look1(); if r~=last then P(n,r); last=r end; cnt[r]=(cnt[r] or 0)+1 end
P('sweep',N0,N1,'HIT',cnt.HIT or 0,'early',cnt.early or 0,'empty',cnt.empty or 0,'late',cnt.late or 0)
