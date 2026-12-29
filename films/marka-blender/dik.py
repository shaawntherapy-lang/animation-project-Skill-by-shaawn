# üç parçayı örtüşen yerden diker: kare k zamanı k*60/2.7
import glob,shutil,os
n=0; F=60/2.7; os.makedirs('son',exist_ok=True); P=[sorted(glob.glob(f'sp{p}/*.png')) for p in range(3)]; B=[0,4,8]; print([len(p) for p in P])
KES=[6,10,15.9]
for t in range(int(15.9*F)):
    p=0 if t<KES[0]*F else 1 if t<KES[1]*F else 2; i=t-round(B[p]*F)
    if i<len(P[p]): n+=1; shutil.copy(P[p][i],f'son/{n:04d}.png')
print('kare',n)
