import sys
from sv import load
def fix(s):
    s=bytearray(s); c=(sum(s[:0x7FC])&0xFFFF)^0xFFFF; s[0x7FC]=c&255; s[0x7FD]=c>>8; return bytes(s)
def card(slots,last=0,base=None):
    b=bytearray(b'\xff'*0x2000)
    for i,s in enumerate(slots):
        if s is not None: b[0x800*i:0x800*i+0x7FE]=s[:0x7FE]
    b[0x7FE]=last; b[0x7FF]=base[0x7FF] if base else 0; b[0xFFE]=0
    return bytes(b)
def ok(s): return (sum(s[:0x7FC])&0xFFFF)^0xFFFF==(s[0x7FC]|s[0x7FD]<<8)
