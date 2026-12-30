"""ready.py : checks ready/SWAP_015_READY.srm from power-on: load slot 2, hold Up, B once, save over an old slot, one real mid-frame Reset, load, X menu, Swap"""
import importlib; T=importlib.import_module('try'); from cam import *; import odds2
F_='../ready/SWAP_015_READY.srm'; card=open(F_,'rb').read(); s=lambda i:card[i*0x800:i*0x800+0x7FE]; P=lambda e,k,w:(e.step(k,2),e.step('',w)); coins=lambda x:x[0xAF]+256*x[0xB0]
kero=open('../../smrpg-hunt-kero/guide/KERO_START.srm','rb').read(); print('bytes',len(card),'KERO_START',len(kero),'| end bytes per slot',[card[i*0x800+0x7FE:i*0x800+0x800].hex() for i in range(4)],[kero[i*0x800+0x7FE:i*0x800+0x800].hex() for i in range(4)],'slots 1,3,4 same',s(0)==s(2)==s(3))
p=bytes(srm(15)[:0x7FE]); print('slot 2 against preset 015, bytes that differ:',' '.join('%X:%02X>%02X'%(i,p[i],s(1)[i]) for i in range(0x7FE) if p[i]!=s(1)[i]))
L=T.Lab(card,random.Random(0)); e=L.e
for tg,B,t in ((0,246,29.42),(2,245,29.50)):
    L.rng.seed(tg+7); L.put(); assert L.tofs() and L.pick(1); e.step('A',4); e.step('',60); e.step('U',B-1-64)
    zs=raw(e)[2]; e.step('UB',5); n=0
    while mode(e)==0xC0 and n<90: e.step('U',1); n+=1
    assert L.saveask(tg); c,_=L.reset(t,tg); assert L.tofs(); x=T.S(e,tg); assert L.pick(tg); e.step('A',4); e.step('',300); settle(e); m=e.iram[0x32]; P(e,'X',90); png(e,'ready%d_x'%tg); P(e,'U',30); P(e,'A',120); png(e,'ready%d_swap'%tg)
    print('slot',tg+1,'B frame',B,'Reset %.2f ms, cut %X'%(t,c),'| slot loads',T.ok(x),'coins',coins(x),'members',m,[e.iram[0x33+i] for i in range(m)],'Swap',x[0x452]>>2&1,'height %02X'%x[0x3D4],'| slot 2 untouched',T.S(e,1)==s(1))
# repair: a late Reset, then load slot 3, same jump, save on slot 1
L.rng.seed(3); L.put(); L.tofs(); L.pick(1); e.step('A',4); e.step('U',241); e.step('UB',5); e.step('U',45); L.saveask(0); L.reset(45,0); L.tofs(); print('late: slot 1 coins',coins(T.S(e,0)))
L.pick(2); e.step('A',4); e.step('U',241); e.step('UB',5); e.step('U',45); L.saveask(0); e.step('A',4); e.step('',90); print('repaired slot 1 same bytes as in the file:',T.S(e,0)==s(0))
# cues: landing and sound, frame 1 = A on the file is read
import array; E=[]; L.rng.seed(4); L.put(); L.tofs(); L.pick(1); V=[]
def aud(d,n): V.append(max(map(abs,array.array('h',C.string_at(d,n*4))),default=0)); return n
e._a=C.CFUNCTYPE(C.c_size_t,C.c_void_p,C.c_size_t)(aud); e.lib.retro_set_audio_sample_batch(e._a); e.grab=True; z=[]
for f in range(1,300): V.clear(); e.step('A' if f<5 else 'U',1); E.append(max(V,default=0)); z.append(raw(e)[2])
print('height of Mario, frame 225 on:',z[224:246]); print('loudness, frames 20 to 270, 2 at a time:',' '.join(str(max(E[i:i+2])//100) for i in range(19,270,2)))
