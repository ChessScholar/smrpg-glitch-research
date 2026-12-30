# irq_c3nmi.py: C3 menu interrupt handler (C3:00DF) and all tasks queued with 015B/018A; which reach the SA-1 job starter C3:0651, what they store
import pickle,collections,re
import modules_lib as L
from modules_lib import w,b,r
sites=[]
for i in range(0x30000,0x3FFF0):
    if r[i]==0xA0 and r[i+3]==0x20 and (r[i+4]|r[i+5]<<8) in(0x015B,0x018A): sites.append((i&0xFFFF,r[i+1]|r[i+2]<<8,r[i+4]|r[i+5]<<8))
tasks=sorted({t for _,t,_ in sites}); print('queue sites',len(sites),'tasks',len(tasks),['%04X'%t for t in tasks])
M=L.Map(lambda a:0xC30000<=a<0xC40000)
M.add(0xC300DF,1,0)
for t in tasks: M.add(0xC30000|t,1,0)
M.run()
for _ in range(30):
    if not M.flush(): break
P={k[0]&0xFFFF for k in M.seen}
calls=[i&0xFFFF for i in range(0x30000,0x3FFF0) if r[i]==0x20 and r[i+1]==0x51 and r[i+2]==0x06]
print('0651 callers',len(calls),'reached at interrupt time',['%04X'%c for c in calls if c in P],'instr',len(P))
print('indirect',[('%04X'%(p&0xFFFF),m,'%04X'%v) for p,m,v in M.ij],'tables',{'%04X'%(k[0]):len(v) for k,v in M.tables.items()},'bad',['%06X'%x for x in M.bad])
print('jsl out',sorted({'%06X'%M.ins(p,m,x)[4] for p,m,x in M.seen if M.ins(p,m,x)[1]=='JSL'}))
