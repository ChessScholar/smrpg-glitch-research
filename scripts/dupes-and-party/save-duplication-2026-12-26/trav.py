from sl import *
from nav import nav
from smrpg_static import Rom
R=Rom('../jp.sfc','names.json')
def px(x,y): return R and None
def exxy(L,dest):
    from smrpg_static import cell_center
    for x in R.exits(L):
        if x['dest']==dest and x['type']==0: return cell_center(x['x'],x['y'])
def fxy(L,ev):
    from smrpg_static import cell_center
    return [cell_center(f['x'],f['y']) for f in R.fields(L)[2] if f['event']==ev]
def calm(e,n=3000):
    e.step('',60)
    for _ in range(4):
        if mode(e)==0xC0 and e.iram[0x113]==0xFF and controllable(e): return True
        mash(e,n)
    return False
def to(e,L,maxn=2500,jump=False):
    a=e.room(); t=exxy(a,L); p=nav(e,L,t,maxn=maxn,jump=jump)
    print('  %X->%X'%(a,L),'ok' if p else 'FAILED at %s target %s'%(e.pos(),t),flush=True)
    if p: e.step('',150)
    return bool(p)
