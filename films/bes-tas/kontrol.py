# büyütülmüş kare = render karesi mi?
import glob,cv2,sys
k=n=0
for f in sorted(glob.glob('ara/[ABCDE]/*.png')):
    p,b=f.split('/')[1:]; a=cv2.imread(f); c=cv2.imread(f'r/{p}{b}'); n+=1
    d=abs(cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA).astype(int)-cv2.resize(c,(270,480),interpolation=cv2.INTER_AREA)).max(2)
    if (d>45).sum()>40: k+=1; print('BOZUK',f,(d>45).sum())
print('kontrol',n,'kare, bozuk',k); sys.exit(k>0 or n==0)
