# window length if HDMA were heavier: 144 bytes x 52 clocks, line 1364, refresh 40
for n,(ch,by,ind) in {'none':(0,0,0),'menu now (measured 7936)':(1,2,0),'8 ch x 4 bytes, impossible best':(8,4,0),'same + indirect reload every line':(8,4,1)}.items():
    lost=40+(18+ch*(8+8*by+16*ind) if ch else 0); clk=144*52*1364/(1364-lost); print('%-36s %5d clk %.3f ms'%(n,clk,clk/21477.27))
