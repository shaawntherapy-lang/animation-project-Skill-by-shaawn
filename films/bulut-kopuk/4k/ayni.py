# eski parça yeni programla birebir aynı mı? (3 kare; sıkıştırma payı dışında fark yoksa 0 döner)
import sys,subprocess,numpy as np,cv2
d,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); o=f'/home/user/{d}/pc_tisort/{i:05d}.mkv'; ad=(n-1)//2
R=lambda c,**k:subprocess.run(c,capture_output=True,**k).stdout
b=2160*3840*3; y=R(['./film4h',str(i),'3',str(ad),'120'],cwd=f'/home/user/{d}')
e=R(['ffmpeg','-v','error','-i',o,'-vf',f"select='not(mod(n\\,{ad}))',scale=in_color_matrix=bt709:in_range=tv,format=rgb24",'-fps_mode','passthrough','-frames:v','3','-f','rawvideo','-'])
if len(y)!=3*b or len(e)!=3*b: sys.exit(2)
m=0
for k in range(3):
    A,B=[cv2.resize(np.frombuffer(z[k*b:(k+1)*b],np.uint8).reshape(3840,2160,3),(270,480),interpolation=cv2.INTER_AREA).astype(np.float32) for z in (y,e)]; D=np.abs(A-B); m=max(m,np.percentile(D,99.9),D.max()/3)
print(d,i,round(float(m),2),flush=True); sys.exit(0 if m<5 else 1)
