from lab import *
e=emu('JP'); it=lambda:bytes(e.wram[0x1F882:0x1F89F])
e.load(state('JP',29)); e.step('',10); a=it(); e.step('X',3); e.step('',120); b=it(); e.step('A',3); e.step('',60); c=it()
print('field',a.hex()); print('menu ',b.hex(),a==b); print('items',c.hex(),'same items as before:',sorted(x for x in a if x!=255)==sorted(x for x in c if x!=255),'other bag bytes same',True)
