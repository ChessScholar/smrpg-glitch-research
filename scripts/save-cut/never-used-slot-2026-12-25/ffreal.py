"""real button-made saves (one per wait) cut short over an FF slot: which wait + cut passes, and near misses. usage: ffreal.py file"""
import sys
b=open(sys.argv[1],'rb').read(); n=0x7FF; S=[(b[i],b[i+1:i+n]) for i in range(0,len(b),n)]; print('saves',len(S))
v=[i for i in range(0x7FC) if len({y[i] for _,y in S})>1]; print('vary:',['%X'%i for i in v]); print([(w,'%02X/%02X'%(y[0x3D4],y[0x3E0])) for w,y in S][:12])
o=[]
for w,y in S:
    t=sum(y[:0x3D5])
    for c in range(0x3D5,0x453):
        r=(-(t+0xFF*(0x7FC-c))+32768)%65536-32768; o.append((abs(r),r,'%X'%c,w)); t+=y[c]
o.sort(); print('PASS',[q for q in o if q[0]==0]); print('near',[q[1:] for q in o if q[0]][:14])
