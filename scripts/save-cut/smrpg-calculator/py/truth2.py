# independent of the page: names read straight from the ROM, one table entry per id; totals of the front part from the raw save files
import sys,json; sys.path.insert(0,'py'); from dump import P; import chart
b=open('jp.sfc','rb').read(); G={k:v[0] for k,v in chart.L.items()}; G.update({0x5B:'ー',0x2A:'・',0x20:''})
for i in range(0x30,0x5B): G.setdefault(i,chr(i))
nm={i:''.join(G.get(x,'') for x in b[0x3A41FC+15*i+1:0x3A41FC+15*i+11]) for i in range(5,177)}
json.dump(dict(names=nm,front=[sum(d[:0xCF]) for _,d in P],price={i:b[0x3A3BFF+2*i]|b[0x3A3C00+2*i]<<8 for i in range(5,177)}),open('web/truth2.json','w'))
