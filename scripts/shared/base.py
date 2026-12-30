import sys,os,ctypes as C
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from rx import *
k=C.WinDLL('kernel32'); k.GetCurrentProcess.restype=C.c_void_p; k.SetPriorityClass.argtypes=[C.c_void_p,C.c_uint32]; k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
