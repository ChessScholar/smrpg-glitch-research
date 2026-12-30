function hopk(k) hold('A',2); local seen,land=false,nil; local n=0; local target
 while n<420 do n=n+1; local z=memory.read_u16_le(0x2004,D); local inroom=room()==337 and mode()==0xC0; if inroom and z>0 then seen=true end; if inroom and seen and z==0 and not land then land=n; target=land+k end
  hold((target and n>=target and n<target+6) and 'Up B' or 'Up',1); if land and mode()==0xC3 then break end end
 fa(150); return mode()==0xC3 and memory.read_u8(0x2004,D) or -1 end
