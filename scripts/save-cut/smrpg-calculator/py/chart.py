# letter chart: total T (coins + EXP + Jumps/2 + 26 if LV 2, coins 256..511) -> third letter, code T-181
H="""あいうえおらりるれろヴ
かきくけこがぎぐげごー
さしすせそざじずぜぞ・
たちつてとだぢづでど_
なにぬねのばびぶべぼ_
はひふへほぱぴぷぺぽ_
まみむめもんっゃゅょ_
やゆよわをぁぃぅぇぉ_""".split('\n')
K="""アイウエオラリルレロヴ
カキクケコガギグゲゴ〜
サシスセソザジズゼゾ・
タチツテトダヂヅデド_
ナニヌネノバビブベボ_
ハヒフヘホパピプペポ_
マミムメモンッャュョ_
ヤユヨワヲァィゥェォ_""".split('\n')
R="70 72 74 76 78 BC BE C0 C2 C4 CC|7A 7C 7E 80 82 CE D0 D2 D4 D6 5B|84 86 88 8A 8C D8 DA DC DE E0 2A|8E 90 92 94 96 E2 E4 E6 E8 EA 20|98 9A 9C 9E A0 EC EE F0 F2 F4 20|A2 A4 A6 A8 AA F6 F8 FA FC FE 20|AC AE B0 B2 B4 CA 5E 6A 6C 6E 20|B6 B8 BA C6 C8 60 62 64 66 68 20".split('|')
L={}
for r in range(8):
    for c,x in enumerate(R[r].split()):
        v=int(x,16)
        if v>=0x5E: L[v]=(H[r][c],'hiragana',r+1,c+1); L[v+1]=(K[r][c],'katakana',r+1,c+1)
if __name__=='__main__':
    miss=[t for t in range(300,437) if t-181 not in L]; print('missing',miss)
    print(''.join(L[t-181][0] for t in range(300,437) if t-181 in L))
    print(L[0x9F],L[0xBF],L[0xBD])
