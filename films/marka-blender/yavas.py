# kayıtları yavaşlatır: S kat; imleç 60 fps ara değerle akar. Her bölüm: [x,y,basış,tuş,sayaç,kaynakKare]
import json
S=1.38; KES={9:26}; HOOK=58; GEC=84; FILM0=1180; FILM1=1562   # son: gerçek film kareleri
def B():
    R=[]
    for i in range(1,10):
        L=json.load(open(f'f/b{i}/log.json')); n=len(L)-KES.get(i,0); o=[]
        for k in range(int(n*S)):
            q=min(k/S,n-1); a=int(q); b=min(a+1,n-1); u=q-a; o.append([L[a][0]*(1-u)+L[b][0]*u,L[a][1]*(1-u)+L[b][1]*u,L[a][2],L[a][3],L[a][4],a])
        R.append(o)
    return R
SON=FILM1-FILM0+1
if __name__=='__main__':
    b=B(); r=sum(map(len,b)); print('kayıt sn',r/60,'toplam sn',(HOOK+r+SON)/60)
