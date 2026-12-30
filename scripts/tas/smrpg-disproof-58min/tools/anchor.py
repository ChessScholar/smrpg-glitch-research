# writes a copy of the movie that starts from a given save memory; inputs untouched
import zipfile,sys
src,fill,dst=sys.argv[1:4]; opt=sys.argv[4:]
z=zipfile.ZipFile(src); o=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for n in z.namelist():
    d=z.read(n)
    if n=='Header.txt' and fill!='-': d=d.rstrip()+b'\r\nStartsFromSaveRam True\r\n'
    if n=='SyncSettings.json':
        for kv in opt:
            a,b=kv.split('='); assert a.encode() in d; d=d.replace(a.encode(),b.encode())
        if opt: print(d.decode())
    o.writestr(n,d)
if fill!='-': o.writestr('MovieSaveRam.bin',open(fill,'rb').read())
o.close()
