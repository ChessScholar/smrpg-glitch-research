# Paper jump: from standing on object A (cell,z,npc) can Mario get on object B. Units px. Sizes from DD:B800, boxes from C0:84DE, rise from C0:17FA (dz = v-4, v -= 8, start 6Ch).
import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.argv=sys.argv[:1]
sys.path.insert(0,os.path.join(B,'scripts')); os.chdir(os.path.join(B,'scripts'))
from absfind import r
def box(n): return ((r[0x1DB804+7*n]&15)+1)*4-1,((r[0x1DB804+7*n]>>4)+1)*4-1,((r[0x1DB805+7*n]&31)+1)*2
def pq(x,y): X=x*32+16*(y&1); return X+16*8*y/8*1.0,X-2*8*y
def c(x,y): X=x*32+16*(y&1); return X+2*8*y,X-2*8*y
z=0;v=0x6C;H=[]
while z>=0: z+=(v-4)/16; v-=8; H.append(z)
print('rise per frame',H[:20])
tr,ch=(29,35),(28,31)
print('trampoline box',box(100),'chest box',box(503),'Mario box',box(0))
for nm,a in (('trampoline',tr),('chest',ch),('cell 27,28',(27,28)),('cell 27,29',(27,29)),('cell 26,29',(26,29)),('trigger 1819',(29,37))): print(nm,'p,q',c(*a))
