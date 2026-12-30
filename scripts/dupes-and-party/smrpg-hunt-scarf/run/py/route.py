import re,os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','py')
def src(f,names):
    t=open(os.path.join(P,f),encoding='utf8').read(); out=[]
    for n in names:
        m=re.search(r'^def %s\(.*?(?=^\S)'%n,t+'\nX',re.S|re.M); out.append(m.group(0))
    return '\n'.join(out)
