# object-shown table: build code C1:5BB8 and the reader C0:99xx
from d65 import dis
r=open('jp.sfc','rb').read()
def d(a,n,m=1,x=0,t=''): print('##',t); print(dis(r,a,n,m,x,out=1))
d(0xC15B80,34,0,0,'C1:5BB8 builder'); d(0xC09990,60,1,0,'C0:999A reader')
