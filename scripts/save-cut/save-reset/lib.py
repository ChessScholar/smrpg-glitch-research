import glob,os
def slots(folder):
    out=[]
    for f in sorted(glob.glob(folder+'/*')):
        b=open(f,'rb').read()
        for s in range(4):
            d=b[s*0x800:s*0x800+0x800]
            if len(d)<0x800 or d[0]==0xFF: continue
            if (sum(d[:0x7FC])&0xFFFF)^0xFFFF!=(d[0x7FC]|d[0x7FD]<<8): continue
            out.append((os.path.basename(f)[:28],s,d))
    return out
