import sys; from paths import *; from d65 import dis
JP=open(ROMS['JP'],'rb').read(); US=open(ROMS['US'],'rb').read()
def w(o,r=JP): return r[o]|r[o+1]<<8
def D(a,n=40,m=1,x=0,r=JP): return dis(r,a,n,m,x,out=1)
def S(t,a,n,m=1,x=0,r=JP):
    print('--',t); o=[]
    for l in D(a,n,m,x,r).split('\n'): o.append(l[3:7]+' '+' '.join(l[22:].split()).replace('$C0',''))
    print(' ; '.join(o))
def refs(a,r=JP,banks=(0,0x40000)):
    lo,hi=a&255,a>>8; out=[]
    for i in range(*banks):
        if r[i+1]==lo and r[i+2]==hi and r[i] in (0x0c,0x0d,0x1c,0x8d,0x8e,0x8c,0x9c,0xad,0xae,0xac,0xce,0xee,0xcd,0x2c,0x2d,0x8f,0xaf,0x9d,0xbd,0x99,0xb9): out.append('%06X:%02X'%(i,r[i]))
    return out
def longrefs(a,r=JP,rng=range(0,0x100000)):
    p=bytes((a&255,a>>8&255,a>>16)); out=[]; i=r.find(p)
    while 0<=i<rng.stop:
        out.append('%06X:%02X'%(0xC00000+i-1,r[i-1])); i=r.find(p,i+1)
    return out
