"""night.py HOURS [SLICE_SECONDS] [WAIT_PID] : long search. Goes round all start points (plain saves 000-015 from before Bowser, and the room start points), a new seed each round, every other round with a strong party.
Each slice is its own process; hits and logs are written at once to out/night. Slices already done (progress.txt, exit 0) are skipped, so it can be stopped and started again.
How many emulators: the number in out/night/WORKERS (1 to 6), read again all the time; when lowered, running slices finish first. Stop: create out/night/STOP (slices finish on their own)."""
import sys, os, time, subprocess, glob, re
H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,'..','out','night'); os.makedirs(O,exist_ok=True); STOP=os.path.join(O,'STOP'); PR=os.path.join(O,'progress.txt')
hours=float(sys.argv[1]); sl=int(sys.argv[2]) if len(sys.argv)>2 else 1200; end=time.time()+hours*3600
def alive(pid): return ('"%s"'%pid) in subprocess.run(['tasklist','/FI','PID eq %s'%pid,'/FO','CSV','/NH'],capture_output=True,text=True).stdout
if len(sys.argv)>3:      # an older runner is still finishing its slices
    while alive(sys.argv[3]): time.sleep(10)
    if os.path.exists(STOP): os.remove(STOP)
def cap():
    try: return min(6,max(1,int(open(os.path.join(O,'WORKERS')).read())))
    except Exception: return 3
st=[str(i) for i in range(16)]+[os.path.relpath(p,H) for p in sorted(glob.glob(os.path.join(H,'..','states','*.st')))]
st=[x for p in zip(st,st[16:]+[None]*2) for x in p if x]      # saves and rooms in turn
old=open(PR).read() if os.path.exists(PR) else ''; DONE={(m[1],int(m[2])) for m in re.finditer(r'done (\S+) seed (\d+) .* exit 0 ',old)}
def jobs():
    k=0
    while True:
        for i,s in enumerate(st):
            if (s,101+k) not in DONE: yield s,101+k,(i+k)%2==0
        k+=1
J=jobs(); run=[]; n=0
def note(*a): print(time.strftime('%m-%d %H:%M'),*a,file=open(PR,'a'),flush=True)
note('start','%.1f'%((end-time.time())/3600),'hours',cap(),'workers',len(st),'start points, slice',sl,'s, already done',len(DONE))
go=lambda: time.time()<end-sl/2 and not os.path.exists(STOP)
while run or go():
    while len(run)<cap() and go():
        s,seed,strong=next(J); run.append((subprocess.Popen([sys.executable,'field.py',s,str(seed),str(sl),'--out','night']+(['--strong'] if strong else []),cwd=H,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=open(os.path.join(O,'errors.txt'),'a')),s,seed,strong,time.time()))
    time.sleep(5)
    for r in run[:]:
        if r[0].poll() is not None: run.remove(r); n+=1; note('done',r[1],'seed',r[2],'strong' if r[3] else 'plain','%d s'%(time.time()-r[4]),'exit',r[0].returncode,'| hits so far',len(glob.glob(os.path.join(O,'hit_*'))))
        elif time.time()-r[4]>sl*1.5+120: r[0].kill(); note('killed, too slow',r[1])
note('end',n,'slices')
