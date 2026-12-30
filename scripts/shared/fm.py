import sys, os, pickle, time
from lab import *
inv=lambda e:bytes(e.wram[S:S+0xB5]); party=lambda e:bytes(e.iram[0x32:0x38]).hex()
coins=lambda e:e.wram[S+0xAF]|e.wram[S+0xB0]<<8
def diff(a,b): return ' '.join('%02X:%02X>%02X'%(i,a[i],b[i]) for i in range(len(a)) if a[i]!=b[i]) or 'nothing'
def setparty(e,l):
    e.iram[0x32]=len(l)
    for i,c in enumerate(l): e.iram[0x33+i]=c
def inn(e):
    c=coins(e)
    for i in range(14):
        e.step('A',2); e.step('',75)
        if coins(e)<c: break
    else: return False
    for i in range(20):
        e.step('',60)
        if e.wram[0xB]==0xC0 and i>8 and controllable(e): break
    return True
