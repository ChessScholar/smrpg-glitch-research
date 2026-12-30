-- tries with no timed jump: Up held, B tapped at a human rate from the load on; the tapping goes on 10-60 frames after the hit
load(rd(R_..'padq.lua'))()
function lj(s,sd) pick(s); LS=s; hold('A',2); local per=5.5+3.5*math.random(); local t=math.random(0,90)+per*math.random(); local on,hit,stop=0,nil,0
 for n=0,480 do if n>=t then on=3; t=t+math.max(4,per+gauss()*0.7) end; hold(on>0 and 'Up B' or 'Up',1); on=on-1; if not hit and n>60 and room()==16 and mode()==0xC3 then hit=n; stop=n+R2(10,60) end; if hit and n>=stop then break end end
 PER=per; fa(170); return hit and mode()==0xC3 and memory.read_u8(0x2004,D) or -1 end
