-- power on with other contents: when does the game itself mark the four slots as empty?
math.randomseed(101); local F={}; for i=0,0x7FFF do F[i]=math.random(0,255) end
for _,t in ipairs{'00','random'} do client.reboot_core(); for i=0,0x7FFF do memory.write_u8(i,t=='00' and 0 or F[i],D) end; local done
 for n=1,900 do movieinp(emu.framecount()+1,emu.framecount()+1); local c=0; for s=0,3 do if memory.read_u8(s*0x800,D)==255 then c=c+1 end end; if c==4 then P(t,'all four slots marked empty at frame',emu.framecount(),'mode',string.format('%02X',mode())); done=true; break end end
 if not done then P(t,'not marked by frame',emu.framecount()) end
 local ch={}; for i=0,0x1FFF do local v=memory.read_u8(i,D); if v~=(t=='00' and 0 or F[i]) then ch[#ch+1]=string.format('%X=%02X',i,v) end end; P('bytes the game changed in the slots:',#ch,table.concat(ch,' ',1,math.min(12,#ch))) end
