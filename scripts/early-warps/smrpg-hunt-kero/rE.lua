-- one round from power-on, no save states. globals keep the round going over several commands
load(rd(R_..'lookE.lua'))()
function goin(s) nav(cursor(),s); LS=s; for i=1,8 do press('A',2,60); if room()~=0 and mode()==0xC0 then break end end; fa(180) end
function menu() for t=1,3 do hopBlock(); if mode()==0xC3 then return true end end; P('no menu',st()); return false end
function begin(seed,sd) math.randomseed(seed); for i=1,30 do math.random() end; card('cardE.bin'); RD={seed=seed,sd=sd,n=0,log={},f0=emu.framecount(),rep=0} end
function go(maxs) local T=os.time(); while os.time()-T<maxs do local l=look1()
  if l=='HIT' then shot('hit'..RD.seed); goin(1); P('seed',RD.seed,'spread',RD.sd,'HIT on try',RD.n,'| repairs',RD.rep,'| seconds a try',string.format('%.0f',(emu.framecount()-RD.f0)/60.1/RD.n),'|',table.concat(RD.log,' '))
    P(' loaded:',st(),'LV',memory.read_u8(0x1F800,'WRAM'),memory.read_u8(0x1F850,'WRAM'),memory.read_u8(0x1F83C,'WRAM'),'bag',bagx()); shot('play'..RD.seed)
    local r0=room(); path{{178,676},{170,684},{150,690},{110,700},{84,722},{80,745}}; for _,k in ipairs{'Down Y','Down Left Y','Down Y'} do if room()==r0 then hold(k,45) end end; fa(150); P(' walked out: room',r0,'->',room()); shot('out'..RD.seed); plainreset(); goin(1); menu(); nav(cursor(),4); press('A',2,200); P(' saved again in slot 4:',ok(4)); plainreset(); goin(4); P(' slot 4 after a Reset:',st(),'LV',memory.read_u8(0x1F800,'WRAM')); return end
  if l~='early' then goin(3); if not menu() then return end; nav(cursor(),1); press('A',2,45); if l=='late' then press('Up',2,20); press('A',2,200) else fa(160) end; if look1()~='early' then P('repair problem',look1()); shot('rp'); return end; RD.rep=RD.rep+1; plainreset() end
  goin(2); if not menu() then return end; nav(cursor(),1); press('A',2,45); press('Up',2,20); fa(math.random(0,30)); rawtry(36+RD.sd*gauss()); title(); RD.n=RD.n+1; RD.log[#RD.log+1]=look1() end
 P('seed',RD.seed,'still going, tries',RD.n,table.concat(RD.log,' ')) end
