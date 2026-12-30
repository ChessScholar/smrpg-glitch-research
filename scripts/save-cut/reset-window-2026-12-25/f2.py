# object-shown commands in all event scripts: room + object, to test against the room number table
import ctx, smrpg_events as E, collections
cnt=collections.Counter(); lowobj=[]; maxroom=0
for i in range(4096):
    try: ops=E.decode_event(ctx.rom,i)[2]
    except Exception: continue
    for o in ops:
        if o['op'] in (0xF2,0xF3,0xF8):
            b=bytes.fromhex(o['raw']); v=b[1]|b[2]<<8; room=v&0x1FF; obj=(v>>9)&0x3F; cnt[(o['op'],room,obj)]+=1; maxroom=max(maxroom,room)
            if obj<0x14: lowobj.append((i,'%02X'%o['op'],'%03X'%room,obj))
print(len(cnt),'distinct; max room %03X'%maxroom,'max obj',max(k[2] for k in cnt)); print('objects below NPC 0:',len(lowobj),lowobj[:20])
import json; json.dump([list(k) for k in cnt],open('f2.json','w'))
