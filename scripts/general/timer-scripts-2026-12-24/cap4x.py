from t279 import R
ex={}
for n in range(510):
    for x in R.exits(n):
        if x['type']==0: ex.setdefault(x['dest'],x['off'])
