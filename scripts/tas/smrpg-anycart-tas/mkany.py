# mkany.py OUT.bk2 KEY(r|P|none) FRAME LASTSEG TOTAL [PATCH...] : Reset press + ChessScholar's normal-saves movie up to the root of the chain + seg/ chain + idle frames
# PATCH = FROM:TO:file.inp replaces movie frames FROM..TO (original numbering) by the lines of file.inp (may have another length)
import zipfile,sys,os
R='C:/SMRPG/smrpg-anycart-tas/'
out,key,fr,last,tot=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5])
z=zipfile.ZipFile(R+'movies/normal_saves.bk2'); L=z.read('Input Log.txt').decode().split('\r\n'); i0=next(i for i,l in enumerate(L) if l.startswith('LogKey'))+1
M=[l for l in L[i0:] if l.startswith('|')]; idle='|    0,..|............|'
ch=[]; n=last
while os.path.exists(R+'seg/%s.inp'%n):
    assert n not in [c[0] for c in ch],n
    q=open(R+'seg/%s.inp'%n).read().split('\n'); p,a,b=q[0][1:].split(); body=[x for x in q[1:] if x]; a=int(a); b=int(b); assert len(body)==b-a,(n,len(body),b-a); ch.append((n,a,b,body)); n=p
ch.reverse(); root=n; f=ch[0][1]; start=f; tail=[]
for n,a,b,body in ch:
    assert a==f,(n,a,f); f=b; tail+=body
base=M[:start]
for p in sorted(sys.argv[6:],key=lambda s:-int(s.split(':')[0])):
    a,b,fn=p.split(':'); base[int(a)-1:int(b)]=[l for l in open(R+fn).read().split('\n') if l.startswith('|')]
lines=base+tail
if key!='none':
    assert lines[0]==idle; lines=[idle]*(fr-1)+[idle.replace(',..|',',.P|' if key=='P' else ',r.|')]+lines
PRE=int(os.environ.get('PRE','0'))
if PRE: lines=lines[:PRE-1]+[idle.replace(',..|',',r.|')]+lines[fr:]
li=max(i+1 for i,l in enumerate(lines) if l[10:22]!='............'); lines+=[idle]*(tot-len(lines)); assert all(len(l)==23 for l in lines)
with zipfile.ZipFile(R+'movies/'+out,'w',zipfile.ZIP_DEFLATED) as o:
    for n in z.namelist():
        if n!='Input Log.txt': o.writestr(n,z.read(n))
    o.writestr('Input Log.txt','\r\n'.join(L[:i0]+lines+['[/Input]','']))
open(R+out.replace('.bk2','.inp'),'w',newline='\n').write('\n'.join(lines)+'\n')
print('root',root,'at',start,'pieces',[(c[0],c[2]) for c in ch],'lines',len(lines),'last input',li,'resets',[i+1 for i,l in enumerate(lines) if 'r' in l[7:10]])
