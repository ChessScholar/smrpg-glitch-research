from lab import *
e=emu('JP'); fs=pickle.load(open(os.path.join(OUT,'fs.st'),'rb'))
def load(slot):
    e.load(fs); c=e.wram[0x92A]
    if c!=slot: press(e,'R' if slot&1 else 'L',2,20)
    e.step('A',2)
def run(fn,maxf=600,trace=False):
    """fn(f) -> buttons. returns first frame room known, first frame z>0, z fraction byte when menu mode C3 comes, frame of menu"""
    fr=None; fz=None; rm=None; zb=None
    for f in range(maxf):
        e.step(fn(f)); m=e.wram[0xB]; z=e.u16(e.bwram,0x2004)
        if rm is None and e.room() not in(0,) and f>10: rm=f
        if rm is not None and m==0xC0 and fz is None and z>0 and z<0x800: fz=(f,z)
        if fz and m==0xC3: return rm,fz,f,hex(z)
    return rm,fz,None,hex(e.u16(e.bwram,0x2004)),e.pos()
if __name__=='__main__':
    load(1); prev=None
    for f in range(260):
        e.step(''); s=(e.room(),e.wram[0xB],e.u16(e.bwram,0x2000),e.u16(e.bwram,0x2002),e.u16(e.bwram,0x2004))
        if s!=prev: print(f,[hex(x) for x in s]); prev=s
    print('hold UB always'); load(1); print(run(lambda f:'UB'))
    print('hold U, B from frame k')
    for k in range(60,230,5): load(1); print(k,run(lambda f:'UB' if f>=k else 'U'))
