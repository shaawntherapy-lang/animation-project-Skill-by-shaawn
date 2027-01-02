import numpy as np,subprocess,sys,wave
SR=48000;T=41.0;H='/home/user/web/ses/ham/'
def y(f,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).copy()
M=np.zeros((int(T*SR),2));db=lambda d:10**(d/20)
def koy(a,t,g,gi=0,ci=0,pan=0):
    a=a*db(g);n=len(a)
    if gi:k=int(gi*SR);a[:k]*=np.linspace(0,1,k)[:,None]
    if ci:k=min(n,int(ci*SR));a[-k:]*=np.linspace(1,0,k)[:,None]**1.5
    a=a*np.array([min(1,1-pan),min(1,1+pan)]);i=int(t*SR);b=a[max(0,-i):];i=max(0,i);b=b[:len(M)-i];M[i:i+len(b)]+=b
norm=lambda a:a/np.abs(a).max()
C=1.38
su=norm(y(H+'442773_71257.mp3','highpass=f=55'));koy(su,C-.014,-5,ci=.5)
koy(norm(y(H+'442773_71257.mp3','asetrate=22050,aresample=48000,lowpass=f=170')),C-.02,-7,ci=1.2)          # ağırlık: aynı kaydın pesi
koy(y(H+'480846_2524442.mp3','highpass=f=200')[int(.0*SR):int(4.2*SR)],C+.25,-3,gi=.4,ci=2.5)                  # dökülen su
w=norm(y(H+'701104_13504080.mp3','lowpass=f=5200'));tp=np.argmax(np.convolve(np.abs(w[:,0]),np.ones(2400)/2400,'same'))/SR
koy(w,C-.12-tp,-17,ci=.3)
g=y(H+'852108_18387771.mp3','highpass=f=140,lowpass=f=7000')[6*SR:int(31.5*SR)];koy(g,0,-15,gi=.5,ci=3.5)
# dünya geçişleri: kaydırma yolunun tersi
TT,a,N=16.2,.9,9;v=1/(TT-a);zs=np.linspace(0,TT,4000);k=np.where(zs<a,v*zs**2/(2*a),np.where(zs>TT-a,1-v*(TT-zs)**2/(2*a),v*(zs-a/2)))*N
lw=norm(y(H+'701104_13504080.mp3','lowpass=f=2600,highpass=f=180'))
for i in range(9): koy(lw,5.2+zs[np.searchsorted(k,i+.63)]-tp,-25+(i%3)*.8,ci=.4,pan=(-1)**i*.22)
for t in(22.9,25.0,27.0,28.85,30.7,32.7): koy(lw,t-tp,-29,ci=.4)
p=y(H+'piyano.mp3','highpass=f=60')[:int(36*SR)];koy(p,C+.10,3.5,gi=.02,ci=3.4)
l=y('logo.wav')[int(3.15*SR):];koy(l,34.35,-10.5,gi=.9)
k=int(1.0*SR);M[-k:]*=np.linspace(1,0,k)[:,None]
open('ham.f32','wb').write(M.astype('f4').tobytes())
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i ham.f32 -af "loudnorm=I=-15:TP=-1.5:LRA=14:linear=true,alimiter=limit=0.84:level=0,aresample=48000" mix.wav',shell=True,check=True)
