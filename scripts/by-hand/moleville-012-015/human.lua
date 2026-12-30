-- plays the written steps with no save states; US=true for the vertical menu
local POS={[1]={0,0},[2]={0,1},[3]={1,0},[4]={1,1}}
function nav(a,b) if US then for i=1,math.abs(b-a) do press(b>a and 'Down' or 'Up',3,30) end else
 local p,q=POS[a],POS[b]; if q[2]~=p[2] then press(q[2]>p[2] and 'Right' or 'Left',3,30) end; if q[1]~=p[1] then press(q[1]>p[1] and 'Down' or 'Up',3,30) end end end
function first(s) return memory.read_u8((s-1)*0x800,D) end
function cursor() return memory.read_u8(0x7FE,D)+1 end
function title() for i=1,9 do fa(70); if i>=4 then press('Start',2,1) end end; fa(150) end
function loadslot(s) nav(cursor(),s); for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180); LS=s end
function menuto(s) hopBlock(); nav(LS,s) end
function saveto(s) menuto(s); if first(s)==255 or s==LS then press('A',2,200) else press('A',2,45); press('Up',2,20); press('A',2,200) end end
function plainreset() joypad.set({Reset=true}); emu.frameadvance(); title() end
function look() local f,st=first(1),memory.read_u8(0x4C5,D); if f==255 then return 'erased' elseif f==4 and st==2 then return 'unchanged' elseif f==5 and st==2 then return 'HIT' elseif f==5 and st==3 then return 'too late' else return 'other '..f..' '..st end end
function gauss() return math.sqrt(-2*math.log(1-math.random()))*math.cos(2*math.pi*math.random()) end
-- offset in ms from the middle of the good moment -> frame, instruction
function when(ms,mid) if ms>=-1.4 and ms<=3.6 then return 2,math.floor(mid+ms/0.00249) elseif ms<-1.4 then local n=mid-560+(ms+1.4)*800; local f=2; while n<0 do n=n+13000; f=f-1 end; return f,math.floor(n) else local n=mid+1446+(ms-3.6)*800; local f=2; while n>13000 do n=n-13000; f=f+1 end; return f,math.floor(n) end end
function tryreset(f,n) if f<=0 then fa(2) else if f>1 then hold('A',f-1) end end; if f>5 then f=5 end
 joypad.set(f>0 and {Reset=true,['P1 A']=true} or {Reset=true}); joypad.setanalog({['Reset Instruction']=n}); emu.frameadvance(); joypad.setanalog({['Reset Instruction']=''}); title() end
function rw(k) fa(math.random(0,k)) end
function human(img,mid,sd,seed,maxt,tag)
 math.randomseed(seed); boot1(img); LS=2
 -- the image opens on 015, so reset first and pick 012 like a person would
 plainreset(); loadslot(1); P('012 loaded:',st(),'lv',w8(0x1F800)); rw(20); saveto(3); shot(tag..'0'); P('spare saved: slot 3 lv/stars/first',memory.read_u8(0x1000,D),memory.read_u8(0x14C5,D),'same first CF bytes as slot 1:',sram(0,0xCF)==sram(0x1000,0xCF))
 plainreset(); loadslot(2); P('015 loaded:',inv()); moleTrade(); P('after shop:',inv(),st()); saveto(2); plainreset()
 local c={}; local seq={}; local repairs=0
 for t=1,maxt do loadslot(2); rw(60); hopBlock(); rw(20); nav(2,1); rw(15); local asked=first(1)~=255; press('A',2,45); if asked then press('Up',2,20) end; rw(25)
  local ms=gauss()*sd; local f,n=when(ms,mid); tryreset(f,n); local k=look(); c[k]=(c[k] or 0)+1; seq[#seq+1]=string.format('%s(%+.1f)',k,ms)
  if k=='HIT' then shot(tag..'1'); P('HIT on try',t,'offset ms',string.format('%.2f',ms)); loadslot(1); P(' loaded:',st(),inv(),'Mario/Geno/Mallow lv',w8(0x1F800),w8(0x1F83C),w8(0x1F850)); rw(30); saveto(4); shot(tag..'2'); plainreset(); nav(cursor(),4); LS=4; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180); P(' slot 4 after a reset:',st(),'coins',coins(),'lv',w8(0x1F800)); break end
  if k~='unchanged' then loadslot(3); rw(40); saveto(1); repairs=repairs+1; local l=look(); if l~='unchanged' then P('REPAIR PROBLEM',l) end; plainreset() end end
 local s=''; for k,v in pairs(c) do s=s..k..'='..v..' ' end; P('counts:',s,'repairs from slot 3:',repairs); P(table.concat(seq,' ')) end
